from modules.sms_detection.detector import analyze_sms


message = """
URGENT! Your bank account will be blocked today.
Verify immediately and share your OTP.
Visit https://example.com
"""

result = analyze_sms(message)

print("\nFRAUDSHIELD AI - SMS ANALYSIS")

print("Prediction:", result["prediction"])
print("Risk Level:", result["risk_level"])
print("Risk Score:", result["risk_score"])

print("\nWarning Indicators:")

for item in result["indicators"]:
    print("-", item)

print("\nExplanation:")
print(result["explanation"])