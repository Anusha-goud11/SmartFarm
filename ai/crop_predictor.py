import joblib
import pandas as pd


class CropPredictor:

    def __init__(self):
        model_path = "ai/models/crop_recommendation_model.pkl"

        self.model = joblib.load(model_path)

    def predict(self, N, P, K, temperature, humidity, ph, rainfall):

        farm_data = pd.DataFrame([{
            "N": N,
            "P": P,
            "K": K,
            "temperature": temperature,
            "humidity": humidity,
            "ph": ph,
            "rainfall": rainfall
        }])

        prediction = self.model.predict(farm_data)

        return prediction[0]