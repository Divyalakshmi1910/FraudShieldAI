from database.history import save_analysis


def test_save_analysis():

    sample_result = {
        "module": "sms_detection",
        "prediction": "Suspicious SMS",
        "risk_level": "High",
        "risk_score": 90,
        "indicators": ["Urgency", "Sensitive information"],
        "explanation": "Multiple warning signs detected."
    }

    analysis_id = save_analysis(sample_result)

    assert analysis_id is not None
    assert analysis_id > 0