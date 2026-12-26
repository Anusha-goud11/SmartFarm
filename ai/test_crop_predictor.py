from crop_predictor import CropPredictor


predictor = CropPredictor()


crop = predictor.predict(
    N=90,
    P=42,
    K=43,
    temperature=25,
    humidity=80,
    ph=6.5,
    rainfall=200
)


print("Recommended Crop:", crop)