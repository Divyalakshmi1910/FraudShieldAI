let selectedModule = "";

function selectModule(module) {

    selectedModule = module;

    const titles = {
        transaction: "Transaction Analysis",
        sms: "SMS Analysis",
        email: "Email Analysis",
        qr: "QR Code Analysis"
    };

    document.getElementById("selectedTitle").textContent =
        titles[module];

    document.getElementById("status").textContent =
        "Selected: " + titles[module];

    document.getElementById("messageInput").placeholder =
        module === "qr"
            ? "QR image upload will be available after backend integration."
            : "Enter content for " + titles[module];
}

document.getElementById("analyseButton").addEventListener(
    "click",
    function () {

        const content = document.getElementById("messageInput").value;

        if (!selectedModule) {
            document.getElementById("status").textContent =
                "Please select a detection module.";

            return;
        }

        if (!content.trim()) {
            document.getElementById("status").textContent =
                "Please enter some content.";

            return;
        }

        document.getElementById("status").textContent =
            "Your submission interface is ready. Backend integration is coming soon.";

    }
);
const moduleSelect = document.getElementById("moduleSelect");

const forms = document.querySelectorAll(".module-form");


function showSelectedForm() {

    const selectedModule = moduleSelect.value;

    forms.forEach(form => {
        form.classList.remove("active");
    });

    document.getElementById(selectedModule + "Form")
        .classList.add("active");

}


moduleSelect.addEventListener("change", showSelectedForm);


showSelectedForm();


document.getElementById("detectionForm")
    .addEventListener("submit", function(event) {

        event.preventDefault();

        alert("Input received! Backend integration will be added later.");

    });