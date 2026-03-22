import json
from datetime import datetime

import paho.mqtt.client as mqtt

from app.core.config import settings
from app.db.database import SessionLocal
from app.models.health_sample import HealthSample


def on_connect(client, userdata, flags, rc, properties=None):
    print("Connected to MQTT broker")
    client.subscribe("wearables/+/telemetry")


def on_message(client, userdata, msg):
    payload = json.loads(msg.payload.decode())
    print("Received MQTT message:", payload)

    db = SessionLocal()
    try:
        sample = HealthSample(
            user_id=payload["userId"],
            device_id=payload["deviceId"],
            timestamp=datetime.fromisoformat(payload["timestamp"].replace("Z", "+00:00")),
            heart_rate=payload["heartRate"],
            spo2=payload["spo2"],
            steps_delta=payload["stepsDelta"],
            hrv=payload["hrv"],
            activity=payload["activity"],
            sleep_stage=payload.get("sleepStage"),
            battery=payload["battery"],
        )
        db.add(sample)
        db.commit()
    finally:
        db.close()


def start_mqtt_consumer():
    client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2)
    client.on_connect = on_connect
    client.on_message = on_message
    client.connect(settings.mqtt_host, settings.mqtt_port, 60)
    client.loop_start()
    return client