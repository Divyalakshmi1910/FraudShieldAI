from datetime import datetime, timezone


def generate_explanation(result):

    module = result.get("module", "Unknown module")

    prediction = result.get(
        "prediction",
        "No prediction available"
    )

    risk_level = result.get(
        "risk_level",
        "Unknown"
    )

    indicators = result.get("indicators", [])

    if not indicators:
        indicators = [
            "No configured warning indicators were detected."
        ]

    recommendations = []

    for indicator in indicators:

        text = indicator.lower()

        if "otp" in text or "sensitive" in text:
            recommendations.append(
                "Never share OTPs, passwords or confidential credentials."
            )

        elif "url" in text or "domain" in text:
            recommendations.append(
                "Verify the destination independently before visiting it."
            )

        elif "payment" in text or "transaction" in text:
            recommendations.append(
                "Verify payment requests through an independently trusted channel."
            )

        elif "urgent" in text:
            recommendations.append(
                "Do not make rushed decisions based on threatening messages."
            )

    recommendations = list(dict.fromkeys(recommendations))

    if not recommendations:
        recommendations.append(
            "Continue to verify important information independently."
        )

    return {
        "module": module,
        "prediction": prediction,
        "risk_level": risk_level,
        "indicators": indicators,
        "explanation": (
            f"{module} identified {len(indicators)} warning indicator(s). "
            f"The current assessment is {risk_level}."
        ),
        "recommendations": recommendations,
        "generated_at": datetime.now(timezone.utc).isoformat()
    }