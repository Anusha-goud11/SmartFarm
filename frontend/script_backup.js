// ==========================================
// FARMER AUTHENTICATION
// ==========================================

async function loadFarmer() {

    try {

        const response = await fetch(
            "http://127.0.0.1:5000/api/me",
            {
                credentials: "include"
            }
        );

        if (!response.ok) {

            // Farmer is not logged in
            window.location.href = "/login.html";

            return;
        }

        const result = await response.json();

        if (result.farmer) {

            const farmer = result.farmer;

            document.getElementById("farmer-info").textContent =
                `Welcome, ${farmer.name} | ${farmer.farm_name || "My Farm"} | ${farmer.location || ""}`;
        }

    } catch (error) {

        console.error(
            "Error checking farmer login:",
            error
        );

    }
}


// ==========================================
// LOGOUT
// ==========================================

async function logoutFarmer() {

    try {

        await fetch(
            "http://127.0.0.1:5000/api/logout",
            {
                method: "POST",
                credentials: "include"
            }
        );

        window.location.href = "/login.html";

    } catch (error) {

        console.error(
            "Logout error:",
            error
        );

    }

}


document
    .getElementById("logout-btn")
    .addEventListener(
        "click",
        logoutFarmer
    );


// Check login first
loadFarmer();



async function loadSensorData() {

    try {

        const response = await fetch(
            "/api/sensor-data/latest"
        );

        const result = await response.json();

        if (result.data) {

            const data = result.data;


            // Basic sensor values

            document.getElementById("soil-moisture").textContent =
                data.soil_moisture + " %";

            document.getElementById("temperature").textContent =
                data.temperature + " °C";

            document.getElementById("humidity").textContent =
                data.humidity + " %";

            document.getElementById("ph").textContent =
                data.ph;


            // NPK values

            document.getElementById("nitrogen").textContent =
                data.N !== null && data.N !== undefined
                    ? data.N + " mg/kg"
                    : "-- mg/kg";

            document.getElementById("phosphorus").textContent =
                data.P !== null && data.P !== undefined
                    ? data.P + " mg/kg"
                    : "-- mg/kg";

            document.getElementById("potassium").textContent =
                data.K !== null && data.K !== undefined
                    ? data.K + " mg/kg"
                    : "-- mg/kg";


            // Rainfall

            document.getElementById("rainfall").textContent =
                data.rainfall !== null &&
                data.rainfall !== undefined
                    ? data.rainfall + " mm"
                    : "-- mm";


            // Last updated time

            document.getElementById("last-updated").textContent =
                "Last updated: " +
                new Date().toLocaleTimeString();

        }

    } catch (error) {

        console.error(
            "Error loading sensor data:",
            error
        );

    }
}



async function loadIrrigationDecision() {

    try {

        const response = await fetch(
            "/api/irrigation-decision"
        );

        const result = await response.json();

        if (result.decision) {

            const decision = result.decision;


            document.getElementById(
                "irrigation-status"
            ).textContent =
                decision.status;


            document.getElementById(
                "irrigation-message"
            ).textContent =
                decision.message;


            document.getElementById(
                "pump-status"
            ).textContent =
                decision.pump_allowed
                    ? "ON"
                    : "OFF";

        }

    } catch (error) {

        console.error(
            "Error loading irrigation decision:",
            error
        );

    }
}



async function loadCropRecommendation() {

    try {

        const response = await fetch(
            "/api/crop-recommendation"
        );

        const result = await response.json();

        if (
            result.recommendation &&
            result.recommendation.crop
        ) {

            const crop =
                result.recommendation.crop;


            document.getElementById(
                "recommended-crop"
            ).textContent =
                crop.charAt(0).toUpperCase() +
                crop.slice(1);

        }

    } catch (error) {

        console.error(
            "Error loading crop recommendation:",
            error
        );

        document.getElementById(
            "recommended-crop"
        ).textContent =
            "Unavailable";
    }
}



let moistureChart;



async function loadSensorHistory() {

    try {

        const response = await fetch(
            "/api/sensor-data/history"
        );

        const result = await response.json();

        if (result.data) {

            const labels = result.data.map(
                reading =>
                    new Date(
                        reading.timestamp
                    ).toLocaleTimeString()
            );


            const moistureValues =
                result.data.map(
                    reading =>
                        reading.soil_moisture
                );


            const ctx =
                document.getElementById(
                    "moistureChart"
                );


            if (moistureChart) {

                moistureChart.destroy();

            }


            moistureChart = new Chart(
                ctx,
                {

                    type: "line",

                    data: {

                        labels: labels,

                        datasets: [{

                            label:
                                "Soil Moisture (%)",

                            data:
                                moistureValues,

                            tension: 0.3

                        }]

                    },

                    options: {

                        responsive: true,

                        maintainAspectRatio: false,

                        scales: {

                            y: {

                                beginAtZero: true,

                                max: 100

                            }

                        }

                    }

                }
            );
        }

    } catch (error) {

        console.error(
            "Error loading sensor history:",
            error
        );

    }
}



async function loadAlerts() {

    try {

        const response = await fetch(
            "/api/irrigation-decision"
        );

        const result = await response.json();

        const alertsContainer =
            document.getElementById(
                "farm-alerts"
            );


        if (
            result.decision &&
            result.decision.irrigation_required
        ) {

            alertsContainer.innerHTML = `

                <div class="alert">

                    <span>⚠️</span>

                    <p>
                        ${result.decision.message}
                    </p>

                </div>

            `;

        } else {

            alertsContainer.innerHTML = `

                <div class="alert normal-alert">

                    <span>✓</span>

                    <p>
                        Farm conditions are currently normal.
                    </p>

                </div>

            `;

        }

    } catch (error) {

        console.error(
            "Error loading alerts:",
            error
        );

    }
}



loadSensorData();

loadIrrigationDecision();

loadCropRecommendation();

loadSensorHistory();

loadAlerts();



setInterval(
    loadSensorData,
    5000
);

setInterval(
    loadIrrigationDecision,
    5000
);

setInterval(
    loadCropRecommendation,
    10000
);

setInterval(
    loadSensorHistory,
    10000
);

setInterval(
    loadAlerts,
    5000
);

// ==========================================
// FARM ALERTS
// ==========================================

async function loadAlerts() {

    try {

        const response = await fetch(
            "http://127.0.0.1:5000/api/alerts"
        );

        const result = await response.json();

        const container =
            document.getElementById("farm-alerts");

        if (!container) {
            return;
        }

        container.innerHTML = "";

        if (result.alerts && result.alerts.length > 0) {

            result.alerts.forEach(alert => {

                let icon = "✓";

                if (alert.type === "danger") {
                    icon = "🔴";
                }
                else if (alert.type === "warning") {
                    icon = "⚠️";
                }
                else if (alert.type === "success") {
                    icon = "✓";
                }

                const alertBox =
                    document.createElement("div");

                alertBox.className =
                    "alert " + alert.type;

                alertBox.innerHTML = `
                    <span>${icon}</span>

                    <div>
                        <strong>${alert.title}</strong>

                        <p>${alert.message}</p>
                    </div>
                `;

                container.appendChild(alertBox);

            });

        }
        else {

            container.innerHTML = `
                <div class="alert success">
                    <span>✓</span>
                    <p>No alerts at this time.</p>
                </div>
            `;

        }

    }
    catch (error) {

        console.error(
            "Error loading farm alerts:",
            error
        );

    }
}