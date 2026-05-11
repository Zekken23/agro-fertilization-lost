# Sistem Cerdas Prediksi Risiko Kehilangan Pupuk (Fertilizer Loss)

Proyek ini adalah *Decision Support System* berbasis data mining yang menggunakan algoritma **XGBoost Classifier**. Sistem ini dibagi menjadi dua bagian: 
1. **Backend (Python/Flask):** Berfungsi sebagai otak *machine learning* untuk memproses prediksi.
2. **Frontend (PHP/HTML):** Berfungsi sebagai antarmuka (*dashboard*) interaktif bagi pengguna.

---

## 📋 Persiapan (Prerequisites)
Sebelum menjalankan proyek, pastikan perangkat Anda sudah memiliki:
- **Python 3.x** beserta *library* pendukung (`flask`, `pandas`, `xgboost`, `scikit-learn`, `joblib`).
- **XAMPP** (untuk menjalankan server Apache / PHP).
- **Visual Studio Code (VS Code)**.

---

## 🚀 Cara Menjalankan Proyek

### Langkah 1: Menyalakan Server AI (Python API)
Model XGBoost harus dinyalakan terlebih dahulu agar dapat menerima data dari antarmuka web.

1. Buka folder utama proyek ini di **VS Code**.
2. Buka terminal terintegrasi di VS Code (Pilih menu `Terminal` > `New Terminal` atau tekan `` Ctrl + ` ``).
3. Jalankan perintah berikut untuk mengaktifkan Flask API:
   ```bash
   python app.py

Project design By 
- Muhammad Yusron Al Ghoni Rizqullah
- M Deanova Wishal
- Dino Alvian
