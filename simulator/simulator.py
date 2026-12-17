import time
import random
import requests


API_URL = API_URL = "http://backend:8000/readings/"

# Active sensors
SENSOR_IDS = [1, 2, 4]


def generate_reading(sensor_id):

    return {
        "sensor_id": sensor_id,
        "temperature": round(random.uniform(20, 35), 2),
        "humidity": round(random.uniform(30, 70), 2),
        "co2": random.randint(400, 1500)
    }


def send_reading(reading):

    try:
        response = requests.post(
            API_URL,
            json=reading,
            timeout=10
        )

        if response.status_code == 201:
            print("Reading sent successfully!")
            print(response.json())

        else:
            print("Failed to send reading:", response.text)

    except requests.RequestException as error:
        print("Connection error:", error)


def main():

    print("IoT Sensor Simulator Started...")

    while True:

        sensor_id = random.choice(SENSOR_IDS)

        reading = generate_reading(sensor_id)

        print("\nGenerated Reading:")
        print(reading)

        send_reading(reading)

        time.sleep(5)


if __name__ == "__main__":
    main()