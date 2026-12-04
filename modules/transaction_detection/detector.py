from datetime import datetime, timezone


def analyze_transaction(
    amount,
    average_amount,
    transactions_last_hour,
    new_payee,
    location_mismatch
):

    risk_score = 0
    indicators = []

    if amount > average_amount * 3:
        risk_score += 30
        indicators.append("Unusually high transaction amount")

    if transactions_last_hour >= 5:
        risk_score += 25
        indicators.append("High transaction frequency")

    if new_payee:
        risk_score += 20
        indicators.append("Transaction involves a new payee")

    if location_mismatch:
        risk_score += 25
        indicators.append("Unusual transaction location")

    if risk_score >= 60:
        risk_level = "High"
        prediction = "Suspicious transaction"

    elif risk_score >= 30:
        risk_level = "Medium"
        prediction = "Transaction requires review"

    else:
        risk_level = "Low"
        prediction = "No major warning signs detected"

    if not indicators:
        indicators.append("No configured warning indicators detected")

    explanation = (
        "The assessment is based on "
        + ", ".join(indicators)
        + "."
    )

    return {
        "module": "transaction_detection",
        "prediction": prediction,
        "risk_level": risk_level,
        "risk_score": risk_score,
        "indicators": indicators,
        "explanation": explanation,
        "timestamp": datetime.now(timezone.utc).isoformat()
    }