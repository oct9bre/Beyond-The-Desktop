from dataclasses import dataclass
from typing import List, Tuple
import math

@dataclass
class ChannelInput:
    discharge: float      # Q (m³/s)
    width: float          # b (m)
    slope: float          # S (m/m)
    mannings_n: float     # n

@dataclass
class ChannelResult:
    normal_depth: float         # y_n (m)
    flow_area: float            # A (m²)
    wetted_perimeter: float     # P (m)
    hydraulic_radius: float     # R (m)
    mean_velocity: float        # V (m/s)
    hydraulic_depth: float      # D (m)
    froude_number: float        # Fr
    flow_regime: str            # "Subcritical", "Critical", or "Supercritical"

@dataclass
class SweepRow:
    depth: float          # y (m)
    discharge: float      # Q (m³/s)
    velocity: float       # V (m/s)
    froude: float         # Fr


class HydraulicsEngine:
    GRAVITY = 9.81  # m/s²

    @staticmethod
    def calculate_discharge(y: float, b: float, slope: float, n: float) -> float:
        """Compute discharge Q for a given depth y using Manning's equation (SI units)."""
        if y <= 0 or b <= 0 or slope <= 0 or n <= 0:
            return 0.0
        A = b * y
        P = b + 2.0 * y
        R = A / P
        # In SI units, Manning's equation is Q = (1 / n) * A * R^(2/3) * S^(1/2)
        return (1.0 / n) * A * (R ** (2.0 / 3.0)) * (slope ** 0.5)

    @classmethod
    def solve_normal_depth(
        cls, 
        q_target: float, 
        b: float, 
        slope: float, 
        n: float, 
        tol: float = 1e-6, 
        max_iter: int = 1000
    ) -> float:
        """
        Solve for normal depth y_n using the bisection method.
        f(y) = Q_computed(y) - q_target = 0
        """
        if q_target <= 0 or b <= 0 or slope <= 0 or n <= 0:
            raise ValueError("All inputs must be positive numbers.")

        # Find initial bracket [y_low, y_high]
        y_low = 1e-4
        y_high = 1.0

        # Expand y_high until f(y_high) >= 0
        iter_count = 0
        while cls.calculate_discharge(y_high, b, slope, n) < q_target:
            y_low = y_high
            y_high *= 2.0
            iter_count += 1
            if iter_count > max_iter:
                raise RuntimeError("Failed to bracket normal depth in bisection search.")

        # Bisection loop
        for _ in range(max_iter):
            y_mid = 0.5 * (y_low + y_high)
            q_mid = cls.calculate_discharge(y_mid, b, slope, n)
            
            if abs(q_mid - q_target) < tol or (y_high - y_low) < tol:
                return y_mid

            if q_mid < q_target:
                y_low = y_mid
            else:
                y_high = y_mid

        raise RuntimeError("Bisection solver exceeded maximum iterations without convergence.")

    @classmethod
    def evaluate(cls, inp: ChannelInput) -> ChannelResult:
        yn = cls.solve_normal_depth(inp.discharge, inp.width, inp.slope, inp.mannings_n)
        
        A = inp.width * yn
        P = inp.width + 2.0 * yn
        R = A / P
        V = inp.discharge / A
        D = A / inp.width
        
        fr = V / math.sqrt(cls.GRAVITY * D)
        
        if abs(fr - 1.0) < 0.01:
            regime = "Critical"
        elif fr < 1.0:
            regime = "Subcritical"
        else:
            regime = "Supercritical"

        return ChannelResult(
            normal_depth=yn,
            flow_area=A,
            wetted_perimeter=P,
            hydraulic_radius=R,
            mean_velocity=V,
            hydraulic_depth=D,
            froude_number=fr,
            flow_regime=regime
        )

    @classmethod
    def generate_sweep(cls, inp: ChannelInput, max_depth: float, steps: int = 50) -> List[SweepRow]:
        """Generate a depth sweep for rating curves and tables."""
        rows = []
        if max_depth <= 0 or steps <= 0:
            return rows
        
        dy = max_depth / steps
        for i in range(1, steps + 1):
            y = i * dy
            q = cls.calculate_discharge(y, inp.width, inp.slope, inp.mannings_n)
            A = inp.width * y
            V = q / A if A > 0 else 0.0
            D = y
            fr = V / math.sqrt(cls.GRAVITY * D) if D > 0 else 0.0
            rows.append(SweepRow(depth=y, discharge=q, velocity=V, froude=fr))
        return rows
