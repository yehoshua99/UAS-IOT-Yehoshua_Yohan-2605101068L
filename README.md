# Monitoring IoT dengan MQTT dan Node-RED

Nama/NIM: Yehoshua Yohan Ary Anando / 2605101068L

Laptop menjadi client sekaligus server. Data CPU, RAM, dan baterai
adalah data asli. Sensor sentuh adalah **simulasi** karena tidak
memakai ESP32.

Alur: client_laptop.py → Mosquitto → Node-RED → Dashboard

## Cara menjalankan

Kebutuhan: Docker Desktop dan Python 3.

1. Di folder `server`, buat akun MQTT lalu jalankan:

```
docker compose run --rm --no-deps --entrypoint mosquitto_passwd mosquitto -c /mosquitto/config/passwd user
docker compose run --rm --no-deps --entrypoint sh mosquitto -c "chmod 644 /mosquitto/config/passwd"
docker compose up -d
```

2. Buka http://localhost:1880, pasang `@flowfuse/node-red-dashboard`,
   import `flows.json`, isi username dan password broker, lalu Deploy.
3. Di folder `client`:

```
python -m pip install -r requirements.txt
python client_laptop.py
```

4. Buka http://localhost:1880/dashboard/page2

## Fitur

- Autentikasi MQTT
- Gauge CPU, RAM, dan sentuh
- Grafik CPU dan sentuh
- Pesan tersimpan saat subscriber offline (QoS 1)

## Pengujian

(masukkan screenshot, contoh: ![Dashboard](docs/screenshots/dashboard.png))

## Analisis

(tulis sendiri)
