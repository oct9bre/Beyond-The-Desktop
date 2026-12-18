import pytest
from open_channel.core.hydraulics import HydraulicsEngine, ChannelInput
from open_channel.core.validator import validate_inputs, ValidationError
from open_channel.core.exporter import Exporter
import os

def test_manning_discharge():
    # Test discharge calculation for known geometry: b=2.0, y=1.0, S=0.001, n=0.015
    # A = 2.0, P = 4.0, R = 0.5
    # Q = (1/0.015) * 2.0 * (0.5)^(2/3) * (0.001)^(0.5) = 2.6561...
    q = HydraulicsEngine.calculate_discharge(1.0, 2.0, 0.001, 0.015)
    assert q > 0
    assert round(q, 3) == 2.656

def test_bisection_convergence():
    # Test solving normal depth for Q = 2.0 m3/s, b = 2.0, S = 0.001, n = 0.015
    inp = ChannelInput(discharge=2.0, width=2.0, slope=0.001, mannings_n=0.015)
    result = HydraulicsEngine.evaluate(inp)
    
    assert result.normal_depth > 0
    # Verify calculated discharge at normal depth equals target Q
    computed_q = HydraulicsEngine.calculate_discharge(result.normal_depth, inp.width, inp.slope, inp.mannings_n)
    assert abs(computed_q - inp.discharge) < 1e-4
    assert result.flow_regime in ["Subcritical", "Critical", "Supercritical"]

def test_validator_valid():
    inp = validate_inputs("2.0", "2.0", "0.001", "0.015")
    assert inp.discharge == 2.0
    assert inp.width == 2.0
    assert inp.slope == 0.001
    assert inp.mannings_n == 0.015

def test_validator_invalid_values():
    with pytest.raises(ValidationError):
        validate_inputs("0", "2.0", "0.001", "0.015")
    with pytest.raises(ValidationError):
        validate_inputs("-1.0", "2.0", "0.001", "0.015")
    with pytest.raises(ValidationError):
        validate_inputs("abc", "2.0", "0.001", "0.015")

def test_exporter(tmp_path):
    inp = ChannelInput(discharge=2.0, width=2.0, slope=0.001, mannings_n=0.015)
    sweep = HydraulicsEngine.generate_sweep(inp, max_depth=3.0, steps=10)
    
    file_path = tmp_path / "test_export.csv"
    Exporter.export_csv(str(file_path), sweep)
    
    assert file_path.exists()
    content = file_path.read_text(encoding="utf-8")
    assert "Water Depth (m),Discharge (m3/s)" in content
    assert len(content.splitlines()) == 11
