from datetime import datetime, timezone
import re


def analyze_sms(message):

    risk_score = 0
    indicators = []

    text = message.lower()

    urgency_words = [
        "urgent",
        "immediately",
        "expire today",
        "act now",
        "account blocked",
        "account suspended"
    ]

    sensitive_words = [
        "otp",
        "password",
        "pin",
        "bank details",
        "card number",
        "cvv"
    ]

    reward_words = [
        "you won",
        "congratulations",
        "claim your prize",
        "lottery",
        "free gift"
    ]

    for word in urgency_words:
        if word in text:
            risk_score += 20
            indicators.append("Urgent or threatening language")
            break

    for word in sensitive_words:
        if word in text:
            risk_score += 30
            indicators.append("Request involving sensitive information")
            break

    for word in reward_words:
        if word in text:
            risk_score += 20
            indicators.append("Unexpected reward or prize claim")
            break

    urls = re.findall(r"https?://[^\s<>\"']+", message)

    if urls:
        risk_score += 20
        indicators.append("Message contains a URL requiring inspection")

    risk_score = min(risk_score, 100)

    if risk_score >= 60:
        risk_level = "High"
        prediction = "Potential scam message"

    elif risk_score >= 30:
        risk_level = "Medium"
        prediction = "Message requires further review"

    else:
        risk_level = "Low"
        prediction = "No major configured warning signs detected"

    if not indicators:
        indicators.append("No configured warning indicators detected")

    return {
        "module": "sms_detection",
        "prediction": prediction,
        "risk_level": risk_level,
        "risk_score": risk_score,
        "indicators": indicators,
        "explanation": "Assessment based on: " + ", ".join(indicators),
        "timestamp": datetime.now(timezone.utc).isoformat()
    }