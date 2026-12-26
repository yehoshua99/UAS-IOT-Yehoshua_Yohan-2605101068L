import json
import random
import time
from getpass import getpass

import paho.mqtt.client as mqtt
import psutil

BROKER = "127.0.0.1"
PORT = 1883
USERNAME = "user"
TOPIC = "praktikum/iot"


def on_connect(client, userdata, flags, reason_code, properties):
    print("Status koneksi MQTT:", reason_code)


client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2)
client.username_pw_set(USERNAME, getpass("Password MQTT: "))
client.on_connect = on_connect
client.connect(BROKER, PORT)
client.loop_start()

psutil.cpu_percent()  # pembacaan awal
hitung = 0

try:
    while True:
        time.sleep(1)
        hitung += 1

        # SIMULASI sensor sentuh: tiap 15 detik, 5 detik "tersentuh"
        if hitung % 15 >= 10:
            nilai_touch = random.randint(1000, 1750)
        else:
            nilai_touch = random.randint(1830, 1870)

        baterai = psutil.sensors_battery()

        data = {
            "cpu": psutil.cpu_percent(),
            "ram": psutil.virtual_memory().percent,
            "baterai": baterai.percent if baterai else None,
            "nilai_touch": nilai_touch,
            "status": "TERSENTUH" if nilai_touch < 1800 else "TIDAK TERSENTUH",
            "sumber_touch": "simulasi",
        }

        payload = json.dumps(data)
        client.publish(TOPIC, payload, qos=1)
        print(payload)
except KeyboardInterrupt:
    print("Client dihentikan.")
finally:
    client.disconnect()
    client.loop_stop()