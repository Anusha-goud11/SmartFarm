from flask import Flask, request, jsonify, send_from_directory, session
import sys
import os
from werkzeug.security import generate_password_hash, check_password_hash
# Allow Python to find the ai folder
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from database import (
    initialize_database,
    save_sensor_data,
    get_latest_sensor_data,
    get_sensor_history,
    create_farmer,
    get_farmer_by_email,
    get_farmer_by_id
)

from decision_engine import irrigation_decision
from ai.crop_predictor import CropPredictor
from ai.disease_prediction.predictor import DiseasePredictor
from alert_engine import generate_alerts


app = Flask(__name__)
# ==========================================
# Upload folder for disease images
# ==========================================

UPLOAD_FOLDER = os.path.join(
    os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
    "uploads"
)

os.makedirs(UPLOAD_FOLDER, exist_ok=True)

app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER

# Secret key for login sessions
app.secret_key = "smartfarm-development-secret-key"


# ==========================================
# Initialize database and AI model
# ==========================================

initialize_database()

crop_predictor = CropPredictor()
disease_predictor = DiseasePredictor()


# ==========================================
# Serve Smart Farm Dashboard
# ==========================================

@app.route("/")
def dashboard():
    return send_from_directory("../frontend", "index.html")


# Serve CSS and JavaScript files
@app.route("/<path:filename>")
def frontend_files(filename):
    return send_from_directory("../frontend", filename)


# ==========================================
# Receive sensor data
# ==========================================

@app.route("/api/sensor-data", methods=["POST"])
def receive_sensor_data():

    data = request.get_json()

    print("Received Sensor Data:")
    print(data)

    save_sensor_data(data)

    return jsonify({
        "status": "success",
        "message": "Sensor data received and stored successfully",
        "data": data
    })


# ==========================================
# Get latest sensor data
# ==========================================

@app.route("/api/sensor-data/latest", methods=["GET"])
def latest_sensor_data():

    data = get_latest_sensor_data()

    if data is None:
        return jsonify({
            "status": "success",
            "message": "No sensor data available",
            "data": None
        })

    return jsonify({
        "status": "success",
        "data": data
    })


# ==========================================
# Irrigation decision
# ==========================================

@app.route("/api/irrigation-decision", methods=["GET"])
def get_irrigation_decision():

    sensor_data = get_latest_sensor_data()

    if sensor_data is None:
        return jsonify({
            "status": "error",
            "message": "No sensor data available"
        }), 404

    decision = irrigation_decision(sensor_data)

    return jsonify({
        "status": "success",
        "sensor_data": sensor_data,
        "decision": decision
    })


# ==========================================
# Sensor history
# ==========================================

@app.route("/api/sensor-data/history", methods=["GET"])
def sensor_history():

    history = get_sensor_history()

    return jsonify({
        "status": "success",
        "count": len(history),
        "data": history
    })


# ==========================================
# AI Crop Recommendation
# ==========================================
@app.route("/api/crop-recommendation", methods=["GET"])
def crop_recommendation():

    sensor_data = get_latest_sensor_data()

    if sensor_data is None:
        return jsonify({
            "status": "error",
            "message": "No sensor data available"
        }), 404

    try:

        # ==========================================
        # Get NPK values
        # ==========================================

        N = sensor_data.get("N")
        P = sensor_data.get("P")
        K = sensor_data.get("K")

        # ==========================================
        # Get environmental values
        # ==========================================

        temperature = sensor_data["temperature"]
        humidity = sensor_data["humidity"]
        ph = sensor_data["ph"]

        rainfall = sensor_data.get("rainfall")

        # ==========================================
        # Check whether required AI data exists
        # ==========================================

        if N is None or P is None or K is None or rainfall is None:

            return jsonify({
                "status": "error",
                "message": "NPK and rainfall data are required for crop recommendation",
                "sensor_data": sensor_data
            }), 400

        # ==========================================
        # AI Prediction
        # ==========================================

        crop = crop_predictor.predict(
            N=N,
            P=P,
            K=K,
            temperature=temperature,
            humidity=humidity,
            ph=ph,
            rainfall=rainfall
        )

        # ==========================================
        # Return recommendation
        # ==========================================

        return jsonify({
            "status": "success",
            "sensor_data": sensor_data,
            "recommendation": {
                "crop": crop
            }
        })

    except Exception as e:

        return jsonify({
            "status": "error",
            "message": str(e)
        }), 500

# ==========================================
# FARMER REGISTRATION
# ==========================================

@app.route("/api/register", methods=["POST"])
def register_farmer():

    data = request.get_json()

    if not data:
        return jsonify({
            "status": "error",
            "message": "No registration data received"
        }), 400

    name = data.get("name", "").strip()
    email = data.get("email", "").strip().lower()
    password = data.get("password", "").strip()
    farm_name = data.get("farm_name", "").strip()
    location = data.get("location", "").strip()

    # Validate required fields

    if not name or not email or not password:

        return jsonify({
            "status": "error",
            "message": "Name, email and password are required"
        }), 400

    if len(password) < 6:

        return jsonify({
            "status": "error",
            "message": "Password must contain at least 6 characters"
        }), 400

    # Check whether email already exists

    existing_farmer = get_farmer_by_email(email)

    if existing_farmer:

        return jsonify({
            "status": "error",
            "message": "An account with this email already exists"
        }), 409

    # Hash password

    password_hash = generate_password_hash(password)

    # Create farmer

    farmer_id = create_farmer(
        name,
        email,
        password_hash,
        farm_name,
        location
    )

    return jsonify({
        "status": "success",
        "message": "Farmer account created successfully",
        "farmer_id": farmer_id
    }), 201

# ==========================================
# FARMER LOGIN
# ==========================================

@app.route("/api/login", methods=["POST"])
def login_farmer():

    data = request.get_json()

    if not data:

        return jsonify({
            "status": "error",
            "message": "No login data received"
        }), 400

    email = data.get("email", "").strip().lower()
    password = data.get("password", "")

    if not email or not password:

        return jsonify({
            "status": "error",
            "message": "Email and password are required"
        }), 400

    # Find farmer

    farmer = get_farmer_by_email(email)

    if farmer is None:

        return jsonify({
            "status": "error",
            "message": "Invalid email or password"
        }), 401

    # Verify password

    if not check_password_hash(
        farmer["password_hash"],
        password
    ):

        return jsonify({
            "status": "error",
            "message": "Invalid email or password"
        }), 401

    # Create login session

    session["farmer_id"] = farmer["id"]

    return jsonify({
        "status": "success",
        "message": "Login successful",
        "farmer": {
            "id": farmer["id"],
            "name": farmer["name"],
            "email": farmer["email"],
            "farm_name": farmer["farm_name"],
            "location": farmer["location"]
        }
    })

# ==========================================
# FARMER LOGOUT
# ==========================================

@app.route("/api/logout", methods=["POST"])
def logout_farmer():

    session.clear()

    return jsonify({
        "status": "success",
        "message": "Logged out successfully"
    })

# ==========================================
# CURRENT FARMER
# ==========================================

@app.route("/api/me", methods=["GET"])
def current_farmer():

    farmer_id = session.get("farmer_id")

    if farmer_id is None:

        return jsonify({
            "status": "error",
            "message": "Not logged in"
        }), 401

    farmer = get_farmer_by_id(farmer_id)

    if farmer is None:

        session.clear()

        return jsonify({
            "status": "error",
            "message": "Farmer account not found"
        }), 404

    return jsonify({
        "status": "success",
        "farmer": farmer
    })


# ==========================================
# Farmer Alerts
# ==========================================

@app.route("/api/alerts", methods=["GET"])
def get_alerts():

    sensor_data = get_latest_sensor_data()

    if sensor_data is None:
        return jsonify({
            "status": "error",
            "message": "No sensor data available"
        }), 404

    alerts = generate_alerts(sensor_data)

    return jsonify({
        "status": "success",
        "count": len(alerts),
        "alerts": alerts
    })
# ==========================================
# DISEASE INFORMATION
# ==========================================

DISEASE_INFO = {

    "Healthy Rice Leaf": {
        "description": "The rice leaf appears healthy with no major visible signs of disease.",
        "remedy": "Continue regular monitoring, maintain proper irrigation, and provide balanced nutrients."
    },

    "Brown Spot": {
        "description": "Brown spot is a fungal disease that causes brown lesions on rice leaves.",
        "remedy": "Maintain balanced nutrition, especially potassium, and use an appropriate fungicide when necessary."
    },

    "Bacterial Leaf Blight": {
        "description": "Bacterial leaf blight causes water-soaked lesions that gradually turn yellow and spread across the leaf.",
        "remedy": "Avoid excessive nitrogen, maintain proper field drainage, and use recommended bactericides when necessary."
    },

    "Leaf Blast": {
        "description": "Leaf blast is a fungal disease that produces characteristic spots or lesions on rice leaves.",
        "remedy": "Maintain proper nitrogen levels, avoid excessive moisture, and use a recommended fungicide when necessary."
    },

    "Leaf scald": {
        "description": "Leaf scald causes elongated brown or reddish lesions on rice leaves, often under humid conditions.",
        "remedy": "Improve field management, avoid excessive nitrogen, and apply a suitable fungicide when required."
    },

    "Sheath Blight": {
        "description": "Sheath blight affects the leaf sheaths and is commonly associated with warm and humid conditions.",
        "remedy": "Maintain proper plant spacing, avoid excessive nitrogen, and use an appropriate fungicide when necessary."
    }

}
# ==========================================
# AI Disease Prediction
# ==========================================

@app.route("/api/disease-prediction", methods=["POST"])
def disease_prediction():

    if "image" not in request.files:
        return jsonify({
            "status": "error",
            "message": "No image uploaded"
        }), 400

    image = request.files["image"]

    if image.filename == "":
        return jsonify({
            "status": "error",
            "message": "No image selected"
        }), 400

    try:

        # Save uploaded image
        filename = image.filename

        image_path = os.path.join(
            app.config["UPLOAD_FOLDER"],
            filename
        )

        image.save(image_path)

        # Run AI prediction
        result = disease_predictor.predict(
            image_path
        )

        disease = result["disease"]

        # Get disease information
        info = DISEASE_INFO.get(
            disease,
            {
                "description": "No additional information available.",
                "remedy": "Please consult an agricultural expert for further guidance."
            }
        )

        return jsonify({
            "status": "success",
            "prediction": {
                "disease": disease,
                "confidence": result["confidence"],
                "description": info["description"],
                "remedy": info["remedy"]
            }
        })

    except Exception as e:

        return jsonify({
            "status": "error",
            "message": str(e)
        }), 500
# ==========================================
# Start Flask server
# ==========================================

if __name__ == "__main__":
    app.run(debug=True)