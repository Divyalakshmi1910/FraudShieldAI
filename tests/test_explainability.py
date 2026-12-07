from intelligence.explainability import generate_explanation


sample_result = {
    "module": "sms_detection",
    "prediction": "Potential scam message",
    "risk_level": "High",
    "indicators": [
        "Urgent or threatening language",
        "Request involving sensitive information",
        "Message contains a URL requiring inspection"
    ]
}

result = generate_explanation(sample_result)

print("\nFRAUDSHIELD AI - EXPLAINABLE ANALYSIS")

print("Module:", result["module"])

print("Prediction:", result["prediction"])

print("Risk Level:", result["risk_level"])

print("\nExplanation:")
print(result["explanation"])

print("\nRecommendations:")

for recommendation in result["recommendations"]:
    print("-", recommendation)