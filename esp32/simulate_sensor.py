import requests
import random
import time


API_URL = "http://127.0.0.1:5000/api/sensor-data"


def generate_sensor_data():

    return {
        "N": random.randint(40, 120),
        "P": random.randint(20, 80),
        "K": random.randint(20, 80),

        "soil_moisture": random.randint(20, 80),

        "temperature": round(random.uniform(20, 35), 1),

        "humidity": round(random.uniform(50, 90), 1),

        "ph": round(random.uniform(5.5, 7.5), 2),

        "rainfall": round(random.uniform(50, 250), 1)
    }


def send_sensor_data():

    data = generate_sensor_data()

    response = requests.post(
        API_URL,
        json=data
    )

    print("Sensor data sent:")
    print(data)

    print("\nServer response:")
    print(response.json())

    print("-" * 50)


if __name__ == "__main__":

    while True:

        send_sensor_data()

        time.sleep(10)