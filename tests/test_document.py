import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from modules.document_analysis.detector import analyze_document


result = analyze_document(
    "datasets/sample_document.txt"
)

print("\nFRAUDSHIELD AI - DOCUMENT ANALYSIS")

print("Prediction:", result["prediction"])

print("Risk Level:", result["risk_level"])

print("Risk Score:", result["risk_score"])

print("\nIndicators:")

for indicator in result["indicators"]:
    print("-", indicator)

print("\nExtracted Text:")
print(result["extracted_text"])

print("\nExplanation:")
print(result["explanation"])