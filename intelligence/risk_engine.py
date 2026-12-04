from datetime import datetime, timezone


def assess_risk(detection_results):

    valid_scores = []

    for result in detection_results:

        score = result.get("risk_score", 0)

        if isinstance(score, (int, float)):
            score = max(0, min(100, score))
            valid_scores.append(score)

    if not valid_scores:

        return {
            "module": "risk_assessment",
            "overall_risk_score": 0,
            "risk_level": "Low",
            "prediction": "No assessment data available",
            "modules_analyzed": 0,
            "timestamp": datetime.now(timezone.utc).isoformat()
        }

    overall_score = round(
        sum(valid_scores) / len(valid_scores)
    )

    if overall_score >= 60:

        risk_level = "High"
        prediction = "High risk activity detected"

    elif overall_score >= 30:

        risk_level = "Medium"
        prediction = "Suspicious activity requires review"

    else:

        risk_level = "Low"
        prediction = "No major risk detected"

    return {
        "module": "risk_assessment",
        "overall_risk_score": overall_score,
        "risk_level": risk_level,
        "prediction": prediction,
        "modules_analyzed": len(valid_scores),
        "timestamp": datetime.now(timezone.utc).isoformat()
    }