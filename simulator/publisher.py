import json
import random
import time
from datetime import datetime, timezone
import paho.mqtt.client as mqtt

MQTT_BROKER = "mosquitto"
MQTT_PORT = 1883
MQTT_TOPIC = "health/telemetry"

client = mqtt.Client()

USERS = [
    {"user_id": "u1", "device_id": "d1"},
    {"user_id": "u2", "device_id": "d2"},
    {"user_id": "u3", "device_id": "d3"},
]


def generate_payload(user):
    heart_rate = random.randint(60, 120)
    spo2 = random.randint(92, 100)
    steps = random.randint(0, 20)
    hrv = random.randint(20, 100)

    activity = random.choice(["walking", "running", "idle"])

    sleep_stage = None
    current_hour = datetime.now(timezone.utc).hour

    if 22 <= current_hour or current_hour <= 7:
        sleep_stage = random.choice(["deep", "light", "rem"])

    battery = random.randint(20, 100)

    payload = {
        "userId": user["user_id"],
        "deviceId": user["device_id"],
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "heartRate": heart_rate,
        "spo2": spo2,
        "steps": steps,
        "hrv": hrv,
        "activity": activity,
        "sleepStage": sleep_stage,
        "battery": battery,
    }

    return payload


def main():
    client.connect(MQTT_BROKER, MQTT_PORT, 60)

    while True:
        user = random.choice(USERS)
        payload = generate_payload(user)

        client.publish(MQTT_TOPIC, json.dumps(payload))
        print("Published:", payload)

        time.sleep(2)


if __name__ == "__main__":
    main()