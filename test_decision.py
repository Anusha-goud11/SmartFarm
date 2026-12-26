from backend.decision_engine import irrigation_decision


sensor_data = {
    "soil_moisture": 20,
    "temperature": 32,
    "humidity": 55,
    "ph": 6.4,
    "water_level": 70
}


decision = irrigation_decision(sensor_data)

print("\nIrrigation Decision")
print("-------------------")

for key, value in decision.items():
    print(f"{key}: {value}")