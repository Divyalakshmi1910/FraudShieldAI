import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from modules.email_detection.detector import analyze_email


result = analyze_email(
    sender="security@example.com",
    subject="URGENT! Your account is suspended",
    body="Verify your account immediately. "
         "Send your password and OTP. "
         "Visit https://bit.ly/example"
)

print("\nFRAUDSHIELD AI - EMAIL ANALYSIS")

print("Prediction:", result["prediction"])
print("Risk Level:", result["risk_level"])
print("Risk Score:", result["risk_score"])

print("\nWarning Indicators:")

for indicator in result["indicators"]:
    print("-", indicator)

print("\nExplanation:")
print(result["explanation"])