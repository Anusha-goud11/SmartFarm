import os
import numpy as np
import tensorflow as tf
from PIL import Image


# Model path
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

MODEL_PATH = os.path.join(
    BASE_DIR,
    "model",
    "model_final.h5"
)


# Disease classes
CLASS_NAMES = [
    "Healthy Rice Leaf",
    "Brown Spot",
    "Bacterial Leaf Blight",
    "Leaf Blast",
    "Leaf scald",
    "Sheath Blight"
]


class DiseasePredictor:

    def __init__(self):

        print("Loading disease prediction model...")

        self.model = tf.keras.models.load_model(
            MODEL_PATH
        )

        print("Disease model loaded successfully.")

        print(
            "Model input shape:",
            self.model.input_shape
        )


    def predict(self, image_path):

        # Load image
        image = Image.open(
            image_path
        ).convert("RGB")


        # Same preprocessing used
        # in your previous project
        image = image.resize(
            (128, 128)
        )


        # Convert image to NumPy array
        image_array = np.array(
            image
        ) / 255.0


        # Add batch dimension
        image_array = np.expand_dims(
            image_array,
            axis=0
        )


        # Prediction
        prediction = self.model.predict(
            image_array,
            verbose=0
        )


        # Find highest probability
        class_index = np.argmax(
            prediction[0]
        )


        confidence = (
            float(
                np.max(prediction[0])
            ) * 100
        )


        disease = CLASS_NAMES[
            class_index
        ]


        return {
            "disease": disease,
            "confidence": round(
                confidence,
                2
            )
        }