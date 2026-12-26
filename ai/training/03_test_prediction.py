import joblib
import pandas as pd


# Load trained model
model_path = "ai/models/crop_recommendation_model.pkl"

model = joblib.load(model_path)

print("Model loaded successfully.")


# Example farm conditions
farm_data = pd.DataFrame([{
    "N": 90,
    "P": 42,
    "K": 43,
    "temperature": 25.0,
    "humidity": 80.0,
    "ph": 6.5,
    "rainfall": 200.0
}])


# Predict crop
prediction = model.predict(farm_data)

print("\nFarm Conditions:")
print(farm_data)

print("\nRecommended Crop:")
print(prediction[0])