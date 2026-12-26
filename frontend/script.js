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

            window.location.href = "/login.html";

            return;
        }

        const result = await response.json();

        if (result.farmer) {

            const farmer = result.farmer;


            // ==========================================
            // TOP FARMER BAR
            // ==========================================

            const farmerInfo =
                document.getElementById("farmer-info");

            if (farmerInfo) {

                farmerInfo.textContent =
                    `Welcome, ${farmer.name} | ${
                        farmer.farm_name || "My Farm"
                    } | ${
                        farmer.location || ""
                    }`;
            }


            // ==========================================
            // PROFILE PAGE
            // ==========================================

            const profileName =
                document.getElementById(
                    "profile-name"
                );

            if (profileName) {
                profileName.textContent =
                    farmer.name || "Farmer";
            }


            const profileFarmerName =
                document.getElementById(
                    "profile-farmer-name"
                );

            if (profileFarmerName) {
                profileFarmerName.textContent =
                    farmer.name || "--";
            }


            const profileEmail =
                document.getElementById(
                    "profile-email"
                );

            if (profileEmail) {
                profileEmail.textContent =
                    farmer.email || "--";
            }


            const profileFarmName =
                document.getElementById(
                    "profile-farm-name"
                );

            if (profileFarmName) {
                profileFarmName.textContent =
                    farmer.farm_name || "My Farm";
            }


            const profileLocation =
                document.getElementById(
                    "profile-location"
                );

            if (profileLocation) {
                profileLocation.textContent =
                    farmer.location || "--";
            }

        }

    }
    catch (error) {

        console.error(
            "Error loading farmer profile:",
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

        if (!result.data || result.data.length === 0) {
            console.log("No sensor history available.");
            return;
        }

        const labels = result.data.map(
            reading =>
                new Date(reading.timestamp)
                    .toLocaleTimeString()
        );

        const moistureValues = result.data.map(
            reading =>
                reading.soil_moisture
        );

        const ctx =
            document.getElementById("moistureChart");

        if (!ctx) {
            console.log("Moisture chart canvas not found.");
            return;
        }

        // Destroy previous chart
        if (moistureChart) {
            moistureChart.destroy();
        }

        moistureChart = new Chart(ctx, {

            type: "line",

            data: {

                labels: labels,

                datasets: [{

                    label: "Soil Moisture (%)",

                    data: moistureValues,

                    tension: 0.3,

                    fill: true,

                    pointRadius: 4

                }]

            },

            options: {

                responsive: true,

                maintainAspectRatio: false,

                animation: false,

                scales: {

                    y: {

                        beginAtZero: true,

                        max: 100,

                        title: {
                            display: true,
                            text: "Moisture (%)"
                        }

                    },

                    x: {

                        title: {
                            display: true,
                            text: "Time"
                        }

                    }

                }

            }

        });

    } catch (error) {

        console.error(
            "Error loading sensor history:",
            error
        );

    }
}


loadSensorData();

loadIrrigationDecision();

loadCropRecommendation();

loadSensorHistory();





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


// ==========================================
// PAGE NAVIGATION
// ==========================================

const navItems = document.querySelectorAll(".nav-item");
const pageButtons = document.querySelectorAll("[data-page]");
const pages = document.querySelectorAll(".page");
const pageTitle = document.getElementById("page-title");

const pageTitles = {
    home: "Home",
    dashboard: "Dashboard",
    crop: "Crop Recommendation",
    disease: "Disease Prediction",
    alerts: "Farm Alerts",
    profile: "Farmer Profile"
};


function showPage(pageName) {

    // Hide all pages
    pages.forEach(page => {
        page.classList.remove("active-page");
    });


    // Show selected page
    const selectedPage =
        document.getElementById(pageName + "-page");

    if (selectedPage) {
        selectedPage.classList.add("active-page");
    }


    // Update page title
    if (pageTitle) {
        pageTitle.textContent =
            pageTitles[pageName] || "Smart Farm";
    }


    // Update active sidebar item
    navItems.forEach(item => {

        item.classList.remove("active");

        if (item.dataset.page === pageName) {
            item.classList.add("active");
        }

    });


    // Close mobile sidebar
    const sidebar =
        document.getElementById("sidebar");

    if (sidebar) {
        sidebar.classList.remove("open");
    }

        // Resize chart after Dashboard becomes visible
    if (pageName === "dashboard" && moistureChart) {
        setTimeout(() => {
            moistureChart.resize();
        }, 200);
    }


    if (pageName === "dashboard") {

    setTimeout(() => {

        loadSensorHistory();

    }, 300);

    }
    if (pageName === "alerts") {

    loadAlerts();

}    

}


// Handle navigation buttons
pageButtons.forEach(button => {

    button.addEventListener("click", () => {

        const pageName =
            button.dataset.page;

        showPage(pageName);

    });

});


// ==========================================
// MOBILE MENU
// ==========================================

const menuButton =
    document.getElementById("menu-btn");

if (menuButton) {

    menuButton.addEventListener("click", () => {

        const sidebar =
            document.getElementById("sidebar");

        sidebar.classList.toggle("open");

    });

}

// ==========================================
// DISEASE PREDICTION
// ==========================================

const diseaseImage =
    document.getElementById("disease-image");

const predictDiseaseButton =
    document.getElementById("predict-disease-btn");

const diseasePreview =
    document.getElementById("disease-preview");

const diseasePreviewContainer =
    document.getElementById(
        "disease-preview-container"
    );

const selectedImageName =
    document.getElementById(
        "selected-image-name"
    );


// ==========================================
// IMAGE SELECTION
// ==========================================

if (diseaseImage) {

    diseaseImage.addEventListener(
        "change",
        function () {

            const file =
                this.files[0];

            if (!file) {

                selectedImageName.textContent =
                    "No image selected";

                diseasePreviewContainer.style.display =
                    "none";

                return;
            }


            // Show filename

            selectedImageName.textContent =
                file.name;


            // Show image preview

            const reader =
                new FileReader();

            reader.onload =
                function (event) {

                    diseasePreview.src =
                        event.target.result;

                    diseasePreviewContainer.style.display =
                        "block";

                };

            reader.readAsDataURL(file);

        }
    );

}


// ==========================================
// PREDICT DISEASE
// ==========================================

if (predictDiseaseButton) {

    predictDiseaseButton.addEventListener(
        "click",
        async function () {

            const file =
                diseaseImage.files[0];


            // Check image

            if (!file) {

                showDiseaseError(
                    "Please select a crop leaf image first."
                );

                return;
            }


            // Hide old result/error

            document.getElementById(
                "disease-result"
            ).style.display = "none";

            document.getElementById(
                "disease-error"
            ).style.display = "none";


            // Show loading

            document.getElementById(
                "disease-loading"
            ).style.display = "block";


            // Disable button

            predictDiseaseButton.disabled =
                true;

            predictDiseaseButton.textContent =
                "Analyzing...";


            try {

                const formData =
                    new FormData();

                formData.append(
                    "image",
                    file
                );


                // Send image to Flask

                const response =
                    await fetch(
                        "/api/disease-prediction",
                        {
                            method: "POST",
                            body: formData
                        }
                    );


                const result =
                    await response.json();


                // Check API response

                if (!response.ok ||
                    result.status !== "success") {

                    throw new Error(
                        result.message ||
                        "Disease prediction failed."
                    );

                }


                // Get prediction

                const prediction =
                    result.prediction;


                // Display disease

                document.getElementById(
                    "predicted-disease"
                ).textContent =
                    prediction.disease;


                // Display confidence

                document.getElementById(
                    "disease-confidence"
                ).textContent =
                    prediction.confidence +
                    "%";
                    // Display description

document.getElementById(
    "disease-description"
).textContent =
    prediction.description || "No description available.";


// Display remedy

document.getElementById(
    "disease-remedy"
).textContent =
    prediction.remedy || "No remedy available.";

                


                // Show result

                document.getElementById(
                    "disease-result"
                ).style.display =
                    "block";


            }
            catch (error) {

                console.error(
                    "Disease prediction error:",
                    error
                );

                showDiseaseError(
                    error.message
                );

            }
            finally {

                // Hide loading

                document.getElementById(
                    "disease-loading"
                ).style.display =
                    "none";


                // Enable button

                predictDiseaseButton.disabled =
                    false;

                predictDiseaseButton.textContent =
                    "🔍 Predict Disease";

            }

        }
    );

}


// ==========================================
// DISEASE ERROR MESSAGE
// ==========================================

function showDiseaseError(message) {

    const errorContainer =
        document.getElementById(
            "disease-error"
        );

    const errorMessage =
        document.getElementById(
            "disease-error-message"
        );


    if (errorContainer &&
        errorMessage) {

        errorMessage.textContent =
            message;

        errorContainer.style.display =
            "block";

    }

}

// ==========================================
// CROP RECOMMENDATION PAGE
// ==========================================

async function loadCropPage() {

    try {

        // Get latest sensor data
        const sensorResponse =
            await fetch("/api/sensor-data/latest");

        const sensorResult =
            await sensorResponse.json();

        if (sensorResult.data) {

            const data = sensorResult.data;

            document.getElementById("crop-nitrogen").textContent =
                data.N ?? "--";

            document.getElementById("crop-phosphorus").textContent =
                data.P ?? "--";

            document.getElementById("crop-potassium").textContent =
                data.K ?? "--";

            document.getElementById("crop-moisture").textContent =
                data.soil_moisture ?? "--";

            document.getElementById("crop-temperature").textContent =
                data.temperature ?? "--";

            document.getElementById("crop-humidity").textContent =
                data.humidity ?? "--";

            document.getElementById("crop-ph").textContent =
                data.ph ?? "--";

            document.getElementById("crop-rainfall").textContent =
                data.rainfall ?? "--";
        }


        // Get AI crop recommendation
        const cropResponse =
            await fetch("/api/crop-recommendation");

        const cropResult =
            await cropResponse.json();


        if (
            cropResult.recommendation &&
            cropResult.recommendation.crop
        ) {

            const crop =
                cropResult.recommendation.crop;

            const formattedCrop =
                crop.charAt(0).toUpperCase() +
                crop.slice(1);

            document.getElementById(
                "crop-page-recommendation"
            ).textContent = formattedCrop;

            document.getElementById(
                "crop-recommendation-message"
            ).textContent =
                "Based on the current soil and environmental conditions, " +
                formattedCrop +
                " is recommended by the AI model.";
        }

    }
    catch (error) {

        console.error(
            "Error loading crop recommendation page:",
            error
        );

        const recommendation =
            document.getElementById(
                "crop-page-recommendation"
            );

        if (recommendation) {
            recommendation.textContent =
                "Unable to load recommendation";
        }

    }

}
loadCropPage();
setInterval(
    loadCropPage,
    10000
);
console.log("SMART FARM SCRIPT LOADED");
loadAlerts();