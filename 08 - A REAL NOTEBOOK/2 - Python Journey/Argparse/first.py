import argparse
import numpy as np
def discharge(I: float,n: float,RH: float, A: float) -> float:
    return ((np.sqrt(I)/ n) * (RH ** (2 / 3)) * A)

parser=argparse.ArgumentParser(
    prog='flowcalculator',
    usage='tl3b',
    description='Calculate discharge using Manning equation',
    epilog='Hydraulic Engineering Tools - Algeria 2026',
)

parser.add_argument('-i','--slope',required=True,type=float)
parser.add_argument('-n','--coff',required=True,type=float)
parser.add_argument('-rh','--hradius',required=True,type=float,help="Hydraulic radius (m)")
parser.add_argument('-a','--area',required=True,type=float)

args=parser.parse_args()

flow=discharge(I=args.slope,
               n=args.coff,
               RH=args.hradius,
               A=args.area)

print(f"\n[+] Manning Calculation Results:")
print(f"    - Area:      {args.area:.2f} m²")
print(f"    - Slope:     {args.slope:.4f} m/m")
print(f"    - Flow Rate: {flow:.4f} m³/s\n")