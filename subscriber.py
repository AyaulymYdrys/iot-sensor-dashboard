import json
import sqlite3
import paho.mqtt.client as mqtt
from datetime import datetime

# Создаётся файл sensor_data.db
conn = sqlite3.connect("sensor_data.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS sensor_data (
    timestamp TEXT,
    temperature REAL,
    humidity REAL
)
""")
conn.commit()

def on_message(client, userdata, msg):
    data = json.loads(msg.payload.decode())

    cursor.execute(
        "INSERT INTO sensor_data VALUES (?, ?, ?)",
        (datetime.now(), data["temperature"], data["humidity"])
    )
    conn.commit()

    print("Сохранено:", data)

client = mqtt.Client()
client.connect("localhost", 1883, 60)
client.subscribe("iot/sensor")
client.on_message = on_message

client.loop_forever()
