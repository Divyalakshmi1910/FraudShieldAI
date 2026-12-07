let selectedModule = "";

const moduleSelect = document.getElementById("moduleSelect");
const analyseButton = document.getElementById("analyseButton");
const status = document.getElementById("status");

const moduleTitles = {
    transaction: "Transaction Analysis",
    sms: "SMS Analysis",
    email: "Email Analysis",
    qr: "QR Analysis",
    document: "Document Analysis",
    conversation: "Conversation Analysis"
};

const moduleForms = {
    sms: "smsForm",
    email: "emailForm",
    transaction: "transactionForm",
    qr: "qrForm",
    document: "documentForm",
    conversation: "conversationForm"
};

function selectModule(module) {
    selectedModule = module;

    document.getElementById("selectedTitle").textContent =
        moduleTitles[module] || "Detection Analysis";

    status.textContent =
        "Selected: " + (moduleTitles[module] || module);

    Object.values(moduleForms).forEach(function (formId) {
        const form = document.getElementById(formId);

        if (form) {
            form.hidden = true;
        }
    });

    const selectedForm = document.getElementById(moduleForms[module]);

    if (selectedForm) {
        selectedForm.hidden = false;
    }

    document.getElementById("analysisResults").innerHTML = "";
}

if (moduleSelect) {
    moduleSelect.addEventListener("change", function () {
        selectModule(this.value);
    });

    selectModule(moduleSelect.value);
}

if (analyseButton) {
    analyseButton.addEventListener("click", async function () {
        const input = document.getElementById("messageInput");
        const content = input.value.trim();

        if (!content) {
            status.textContent = "Please enter some content.";
            return;
        }

        if (selectedModule !== "sms") {
            status.textContent =
                "Currently, only SMS detection is connected to the backend.";
            return;
        }

        status.textContent = "Analysing SMS...";

        const loadingMessage =
            document.getElementById("loadingMessage");

        if (loadingMessage) {
            loadingMessage.hidden = false;
        }

        analyseButton.disabled = true;

        try {
            const response = await fetch("/api/analyze/sms", {
                method: "POST",
                headers: {
                    "Content-Type": "application/json"
                },
                body: JSON.stringify({
                    message: content
                })
            });

            const data = await response.json();

            if (!response.ok) {
                throw new Error(data.error || "SMS analysis failed.");
            }

            status.textContent = "Analysis completed successfully.";

            displayResults(data);

        } catch (error) {
            console.error("SMS Analysis Error:", error);

            status.textContent =
                error.message || "Unable to connect to the Flask backend.";

        } finally {
            analyseButton.disabled = false;

            if (loadingMessage) {
                loadingMessage.hidden = true;
            }
        }
    });
}

function displayResults(data) {
    const resultBox = document.getElementById("analysisResults");

    resultBox.innerHTML = "";

    const heading = document.createElement("h3");
    heading.textContent = "SMS Analysis Results";
    resultBox.appendChild(heading);

    const fields = [
        ["Prediction", data.prediction],
        ["Risk Level", data.risk_level],
        ["Risk Score", data.risk_score],
        ["Explanation", data.explanation]
    ];

    fields.forEach(([label, value]) => {
        const paragraph = document.createElement("p");

        paragraph.textContent =
            label + ": " + (value ?? "Not available");

        resultBox.appendChild(paragraph);
    });

    const indicatorsHeading = document.createElement("h4");
    indicatorsHeading.textContent = "Warning Indicators";
    resultBox.appendChild(indicatorsHeading);

    const indicators = Array.isArray(data.indicators)
        ? data.indicators
        : [];

    const indicatorList = document.createElement("ul");

    indicators.forEach(indicator => {
        const item = document.createElement("li");
        item.textContent = indicator;
        indicatorList.appendChild(item);
    });

    resultBox.appendChild(indicatorList);

    const recommendationsHeading = document.createElement("h4");
    recommendationsHeading.textContent = "Recommendations";
    resultBox.appendChild(recommendationsHeading);

    const recommendations = Array.isArray(data.recommendations)
        ? data.recommendations
        : [];

    const recommendationList = document.createElement("ul");

    recommendations.forEach(recommendation => {
        const item = document.createElement("li");
        item.textContent = recommendation;
        recommendationList.appendChild(item);
    });

    resultBox.appendChild(recommendationList);
}