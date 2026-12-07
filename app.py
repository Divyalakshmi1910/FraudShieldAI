from flask import Flask, render_template, request, jsonify

from modules.sms_detection.detector import analyze_sms
from intelligence.risk_engine import assess_risk
from intelligence.explainability import generate_explanation
from database.history import save_analysis

app = Flask(__name__)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/detection")
def detection():
    return render_template("detection.html")


@app.route("/results")
def results():
    return render_template("results.html")


@app.route("/dashboard")
def dashboard():
    return render_template("dashboard.html")


@app.route("/api/analyze/sms", methods=["POST"])
def analyze_sms_api():

    try:
        data = request.get_json()

        if not data or not isinstance(data.get("message"), str):
            return jsonify({
                "error": "Please provide a valid SMS message."
            }), 400

        message = data["message"].strip()

        if not message:
            return jsonify({
                "error": "SMS message cannot be empty."
            }), 400

        # Step 1: Detect SMS warning indicators
        detection_result = analyze_sms(message)

        # Step 2: Calculate overall risk
        risk_result = assess_risk([detection_result])

        # Step 3: Generate explanation
        explanation_result = generate_explanation(detection_result)

        # Step 4: Combine results
        final_result = {
            **detection_result,
            "risk_score": risk_result["overall_risk_score"],
            "risk_level": risk_result["risk_level"],
            "prediction": risk_result["prediction"],
            "explanation": explanation_result["explanation"],
            "recommendations": explanation_result["recommendations"]
        }

        # Step 5: Save analysis
        analysis_id = save_analysis(final_result)

        final_result["analysis_id"] = analysis_id

        # Step 6: Return response
        return jsonify(final_result), 200

    except Exception:
        app.logger.exception("SMS analysis failed")

        return jsonify({
            "error": "Unable to analyse SMS. Please try again."
        }), 500


if __name__ == "__main__":
    app.run(debug=True)