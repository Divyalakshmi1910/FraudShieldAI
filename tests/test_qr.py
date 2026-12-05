import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from modules.qr_analysis.detector import inspect_destination

content = "https://bit.ly/example"

result = inspect_destination(content)

print("\nFRAUDSHIELD AI - QR DESTINATION ANALYSIS")

print("QR Content:", content)

print("\nIndicators:")

for item in result:
    print("-", item)