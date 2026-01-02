import paho.mqtt.client as mqtt
import random
import json
import time

client = mqtt.Client()
client.connect("localhost", 1883, 60)

for _ in range(30):  # НЕ бесконечно
    data = {
        "temperature": round(random.uniform(20, 30), 2),
        "humidity": round(random.uniform(40, 70), 2)
    }

    client.publish("iot/sensor", json.dumps(data))
    print("Отправлено:", data)

    time.sleep(10)  # медленно и безопасно
