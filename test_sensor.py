import requests
import random
import time


for i in range(10):

    sensor_data = {
        "soil_moisture": random.randint(20, 60),
        "temperature": random.randint(25, 35),
        "humidity": random.randint(45, 80),
        "ph": round(random.uniform(5.8, 7.2), 1)
    }

    response = requests.post(
        "http://127.0.0.1:5000/api/sensor-data",
        json=sensor_data
    )

    print(response.json())

    time.sleep(2)