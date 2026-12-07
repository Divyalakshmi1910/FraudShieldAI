from intelligence.risk_engine import assess_risk
from modules.sms_detection.detector import analyze_sms


message = """
URGENT! Your bank account will be blocked today.
Verify immediately and share your OTP.
Visit https://example.com
"""

sms_result = analyze_sms(message)

detection_results = [
    sms_result,
    {"risk_score": 70},
    {"risk_score": 60}
]

result = assess_risk(detection_results)

print("\nFRAUDSHIELD AI - RISK ASSESSMENT")

print("Overall Risk Score:", result["overall_risk_score"])
print("Risk Level:", result["risk_level"])
print("Prediction:", result["prediction"])

print("Modules Analysed:", result["modules_analyzed"])