const demoResult = {
    risk_level: "High",
    risk_score: 85,
    prediction: "Potential suspicious activity",
    indicators: [
        "Urgent language detected",
        "Sensitive information requested",
        "Suspicious payment request"
    ],
    explanation:
        "Multiple warning indicators were detected during analysis."
};

function displayResults(result) {

    document.getElementById("riskLevel").textContent =
        result.risk_level;

    document.getElementById("riskScore").textContent =
        "Risk score: " + result.risk_score + "/100";

    document.getElementById("prediction").textContent =
        result.prediction;

    document.getElementById("explanation").textContent =
        result.explanation;

    document.getElementById("riskBar").style.width =
        result.risk_score + "%";

    const indicatorList =
        document.getElementById("indicators");

    indicatorList.replaceChildren();

    result.indicators.forEach(function(item) {

        const li = document.createElement("li");

        li.textContent = item;

        indicatorList.appendChild(li);

    });

}

displayResults(demoResult);