const riskCanvas = document.getElementById("riskChart");

new Chart(riskCanvas, {

    type: "doughnut",

    data: {

        labels: ["High", "Medium", "Low"],

        datasets: [{

            data: [35, 50, 35],

            backgroundColor: [
                "#ff4d6d",
                "#ffbe55",
                "#00d5ff"
            ]

        }]

    },

    options: {
        responsive: true,
        maintainAspectRatio: false
    }

});


const moduleCanvas = document.getElementById("moduleChart");

new Chart(moduleCanvas, {

    type: "bar",

    data: {

        labels: [
            "Transaction",
            "SMS",
            "Email",
            "QR",
            "Document",
            "Conversation"
        ],

        datasets: [{

            label: "Demo Analyses",

            data: [20, 30, 15, 18, 12, 25],

            backgroundColor: "#00c8e8"

        }]

    },

    options: {

        responsive: true,

        maintainAspectRatio: false,

        scales: {
            y: {
                beginAtZero: true
            }
        }

    }

});