from modules.conversation_analysis.detector import analyze_conversation


messages = [
    "Hello, your account needs verification.",
    "This is urgent. Act now.",
    "Your account will be blocked.",
    "Please share your OTP.",
    "Send money immediately to complete verification."
]

result = analyze_conversation(messages)

print("\nFRAUDSHIELD AI - CONVERSATION ANALYSIS")

print("Prediction:", result["prediction"])
print("Risk Level:", result["risk_level"])
print("Risk Score:", result["risk_score"])
print("Messages Analysed:", result["message_count"])

print("\nIndicators:")

for item in result["indicators"]:
    print("-", item)

print("\nExplanation:")
print(result["explanation"])