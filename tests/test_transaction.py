from modules.transaction_detection.detector import analyze_transaction


result = analyze_transaction(
    amount=50000,
    average_amount=5000,
    transactions_last_hour=6,
    new_payee=True,
    location_mismatch=True
)

print("\nFRAUDSHIELD AI - TRANSACTION ANALYSIS")

print("Prediction:", result["prediction"])
print("Risk Level:", result["risk_level"])
print("Risk Score:", result["risk_score"])

print("\nWarning Indicators:")

for indicator in result["indicators"]:
    print("-", indicator)

print("\nExplanation:")
print(result["explanation"])