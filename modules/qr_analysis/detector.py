from datetime import datetime, timezone
from urllib.parse import urlparse
import ipaddress
import cv2


def inspect_destination(content):

    indicators = []

    parsed = urlparse(content)
    hostname = parsed.hostname

    if parsed.scheme not in ["http", "https"]:
        indicators.append("QR content does not use a standard web URL")

    if parsed.username or parsed.password:
        indicators.append("URL contains embedded login information")

    if hostname:

        try:
            ipaddress.ip_address(hostname)
            indicators.append("URL uses an IP address instead of a domain")

        except ValueError:
            pass

        if hostname.startswith("xn--") or ".xn--" in hostname:
            indicators.append("Domain contains an internationalised label")

        shorteners = [
            "bit.ly",
            "tinyurl.com",
            "t.co",
            "is.gd"
        ]

        if hostname.lower() in shorteners:
            indicators.append("URL uses a link-shortening service")

    if parsed.scheme == "https":
        indicators.append("HTTPS connection is specified")

    if not indicators:
        indicators.append("No configured URL warning signs detected")

    return indicators


def analyze_qr(image_path):

    image = cv2.imread(image_path)

    if image is None:
        return {
            "module": "qr_analysis",
            "prediction": "Unable to read image",
            "risk_level": "Unknown",
            "risk_score": 0,
            "indicators": ["Image could not be loaded"],
            "explanation": "Please provide a valid image file.",
            "timestamp": datetime.now(timezone.utc).isoformat()
        }

    detector = cv2.QRCodeDetector()

    content, points, _ = detector.detectAndDecode(image)

    if not content:
        return {
            "module": "qr_analysis",
            "prediction": "No readable QR code found",
            "risk_level": "Unknown",
            "risk_score": 0,
            "indicators": ["QR code could not be decoded"],
            "explanation": "Please try another QR image.",
            "timestamp": datetime.now(timezone.utc).isoformat()
        }

    indicators = inspect_destination(content)

    suspicious_signs = [
        "URL contains embedded login information",
        "URL uses an IP address instead of a domain",
        "URL contains an internationalised label",
        "URL uses a link-shortening service"
    ]

    risk_score = sum(
        25 for item in indicators
        if item in suspicious_signs
    )

    risk_score = min(risk_score, 100)

    if risk_score >= 50:
        risk_level = "High"
        prediction = "QR destination requires careful review"

    elif risk_score >= 25:
        risk_level = "Medium"
        prediction = "QR destination requires further inspection"

    else:
        risk_level = "Low"
        prediction = "No configured URL warning signs detected"

    return {
        "module": "qr_analysis",
        "prediction": prediction,
        "risk_level": risk_level,
        "risk_score": risk_score,
        "qr_content": content,
        "indicators": indicators,
        "explanation": "Assessment based on: " + ", ".join(indicators),
        "timestamp": datetime.now(timezone.utc).isoformat()
    }