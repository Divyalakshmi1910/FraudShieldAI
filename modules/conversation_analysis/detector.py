from datetime import datetime, timezone


def analyze_conversation(messages):

    indicators = []
    risk_score = 0

    if not messages:
        return {
            "module": "conversation_analysis",
            "prediction": "No conversation provided",
            "risk_level": "Unknown",
            "risk_score": 0,
            "indicators": [],
            "explanation": "Please provide conversation messages.",
            "timestamp": datetime.now(timezone.utc).isoformat()
        }

    conversation = " ".join(messages).lower()

    urgency_words = [
        "urgent",
        "immediately",
        "act now",
        "account blocked",
        "limited time"
    ]

    sensitive_words = [
        "otp",
        "password",
        "pin",
        "cvv",
        "bank details"
    ]

    payment_words = [
        "send money",
        "transfer money",
        "make payment",
        "pay immediately"
    ]

    if any(word in conversation for word in urgency_words):
        risk_score += 20
        indicators.append("Urgency detected across the conversation")

    if any(word in conversation for word in sensitive_words):
        risk_score += 30
        indicators.append("Sensitive information is mentioned")

    if any(word in conversation for word in payment_words):
        risk_score += 25
        indicators.append("Payment-related request detected")

    if len(messages) >= 5:
        indicators.append("Extended conversation requires contextual review")
        risk_score += 10

    risk_score = min(risk_score, 100)

    if risk_score >= 60:
        risk_level = "High"
        prediction = "Potential suspicious conversation"

    elif risk_score >= 30:
        risk_level = "Medium"
        prediction = "Conversation requires further review"

    else:
        risk_level = "Low"
        prediction = "No major configured warning signs detected"

    if not indicators:
        indicators.append("No configured warning indicators detected")

    return {
        "module": "conversation_analysis",
        "prediction": prediction,
        "risk_level": risk_level,
        "risk_score": risk_score,
        "indicators": indicators,
        "explanation": "Assessment based on: " + ", ".join(indicators),
        "message_count": len(messages),
        "timestamp": datetime.now(timezone.utc).isoformat()
    }