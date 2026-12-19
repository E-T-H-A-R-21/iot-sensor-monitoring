
import time
import random
import requests

API_URL = "http://backend:8000/readings/"

# All registered sensors
SENSOR_IDS = [1, 2, 3, 4]

READING_INTERVAL = 5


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
            print(
                f"Sensor {reading['sensor_id']}: "
                "Reading sent successfully!"
            )
        else:
            print("Failed to send reading:", response.text)

    except requests.RequestException as error:
        print("Connection error:", error)


def main():
    print("IoT Sensor Simulator Started...")
    print("Monitoring all registered sensors...")

    while True:

        for sensor_id in SENSOR_IDS:

            reading = generate_reading(sensor_id)

            print("\nGenerated Reading:")
            print(reading)

            send_reading(reading)

            time.sleep(READING_INTERVAL)


if __name__ == "__main__":
    main()
