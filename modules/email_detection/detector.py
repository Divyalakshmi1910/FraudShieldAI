from datetime import datetime, timezone
from urllib.parse import urlparse
import re


def analyze_email(sender, subject, body):

    risk_score = 0
    indicators = []

    email_text = (subject + " " + body).lower()

    urgency_words = [
        "urgent",
        "immediately",
        "act now",
        "account suspended",
        "verify your account",
        "limited time"
    ]

    credential_words = [
        "password",
        "otp",
        "login details",
        "bank details",
        "credit card"
    ]

    for word in urgency_words:
        if word in email_text:
            risk_score += 15
            indicators.append("Urgent or pressure-based language")
            break

    for word in credential_words:
        if word in email_text:
            risk_score += 25
            indicators.append("Request involving sensitive information")
            break

    urls = re.findall(r"https?://[^\s<>\"']+", body)

    suspicious_domains = [
        "bit.ly",
        "tinyurl.com",
        "t.co"
    ]

    for url in urls:

        hostname = urlparse(url).hostname or ""
        hostname = hostname.lower()

        if hostname in suspicious_domains:
            risk_score += 25
            indicators.append("URL uses a known link-shortening service")
            break

        if re.fullmatch(r"\d{1,3}(?:\.\d{1,3}){3}", hostname):
            risk_score += 25
            indicators.append("URL uses an IP address instead of a domain")
            break

    if sender and not re.match(r"^[^@\s]+@[^@\s]+\.[^@\s]+$", sender):
        risk_score += 20
        indicators.append("Sender address has an unusual format")

    risk_score = min(risk_score, 100)

    if risk_score >= 60:
        risk_level = "High"
        prediction = "Potential phishing email"

    elif risk_score >= 30:
        risk_level = "Medium"
        prediction = "Email requires further review"

    else:
        risk_level = "Low"
        prediction = "No major phishing indicators detected"

    if not indicators:
        indicators.append("No configured phishing indicators detected")

    explanation = (
        "The assessment is based on "
        + ", ".join(indicators)
        + "."
    )

    return {
        "module": "email_detection",
        "prediction": prediction,
        "risk_level": risk_level,
        "risk_score": risk_score,
        "indicators": indicators,
        "explanation": explanation,
        "timestamp": datetime.now(timezone.utc).isoformat()
    }