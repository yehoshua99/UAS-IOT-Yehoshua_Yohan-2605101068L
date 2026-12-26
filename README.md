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

## Pengujian

### 1. Client mengirim data lewat MQTT

### 2. Flow Node-RED

### 3. Dashboard gauge

### 4. Grafik sensor sentuh (simulasi)

### 5. Pesan saat subscriber offline diterima kembali

## Analisis

## Analisis Data Monitoring (`praktikum/iot`)

Pengamatan dilakukan melalui dashboard monitoring secara _real-time_ pada topik `praktikum/iot` dalam rentang waktu sekitar **10 menit (11:24 – 11:34)**. Berikut adalah ringkasan metrik dan analisis untuk masing-masing parameter:

### 1. Ringkasan Kondisi Terkini (_Gauge_)

| Parameter             | Nilai Terakhir | Rentang Skala | Status Indikator                 |
| :-------------------- | :------------: | :-----------: | :------------------------------- |
| **Sentuh (Simulasi)** |     `1833`     |  1000 – 2000  | Merah (Tinggi / _Baseline_ atas) |
| **RAM**               |    `89.9%`     |   0% – 100%   | Merah (Tinggi / Mendekati penuh) |
| **CPU**               |     `7.4%`     |   0% – 100%   | Hijau (Normal / Beban rendah)    |

---

### 2. Analisis Grafik CPU

- **Rentang Nilai:** Berfluktuasi di antara kisaran **~2% hingga ~46%**, dengan _baseline_ beban kerja harian/normal berada di kisaran **3% – 15%**.
- **Lonjakan (_Spike_):** Terjadi beberapa lonjakan beban sesaat yang bersifat periodik/acak:
  - Lonjakan tertinggi terjadi sesaat setelah pukul **11:24** yang menyentuh **~46%**.
  - Lonjakan signifikan lainnya terjadi di sekitar pukul **11:25:30** (~36%) dan menjelang **11:33** (~40%).
  - Beberapa lonjakan minor berada di kisaran **20% – 31%**.
- **Interpretasi:** Secara keseluruhan, pemrosesan CPU tergolong sangat ringan dan stabil (terlihat dari nilai akhir `7.4%` pada indikator hijau). Lonjakan sesaat kemungkinan dipicu oleh eksekusi _background process_, pengiriman payload MQTT secara berkala, atau proses pembacaan dan _rendering_ data pada perangkat.

### 3. Analisis Grafik Sentuh (Simulasi)

- **Rentang Nilai:** Bergerak di antara **~1.000 hingga ~1.870**.
- **Pola Data:** Menunjukkan pola **osilasi / penurunan tajam yang sangat rapat dan berulang** sepanjang waktu pengamatan.
  - _Baseline_ nilai cenderung konstan di area atas (**~1.830 – 1.870**).
  - Secara berkala, nilai turun tajam (_drop_) menuju kisaran **1.000 – 1.200**, lalu segera kembali ke _baseline_ atas.
- **Interpretasi:** Pola ini mencerminkan karakteristik data sensor sentuh kapasitif (atau simulasi _trigger_ pulsa) di mana nilai tinggi merepresentasikan kondisi _idle_ (tidak tersentuh), sedangkan penurunan tajam merepresentasikan kejadian/simulasi sentuhan (_active trigger_) yang berlangsung secara terus-menerus selama sesi pengujian.

### 4. Evaluasi Penggunaan RAM

- Pada tampilan _gauge_, penggunaan **RAM berada di angka `89.9%`** (zona merah).
- **Catatan Teknis:** Meskipun beban CPU rendah (`7.4%`), konsumsi memori yang hampir menyentuh `90%` perlu diperhatikan karena berpotensi menyebabkan _bottleneck_, _swapping_, atau _crash_ apabila sistem menjalankan proses tambahan dalam waktu lama.

---

### Kesimpulan & Rekomendasi

1. **Stabilitas Komputasi:** Beban CPU sangat aman dan responsif dalam menerima serta memvisualisasikan aliran data dari topik `praktikum/iot`.
2. **Validasi Simulasi:** Grafik Sentuh (Simulasi) berjalan sesuai pola yang diharapkan dengan pemisahan yang jelas antara nilai _baseline_ (~1.850) dan _trigger_ sentuhan (turun hingga ~1.000).
3. **Optimasi Memori:** Disarankan untuk mengecek proses yang memakan kapasitas RAM tinggi (89.9%) dan memantau apakah terjadi _memory leak_ selama dashboard atau skrip simulasi berjalan.
