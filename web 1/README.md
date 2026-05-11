# Sistem Prediksi Risiko Kehilangan Pupuk

Flask memakai model XGBoost dari `xgboost_fertilizer_model.pkl`, menampilkan form web, dan menjalankan prediksi dalam satu aplikasi. Input kategori di-encode ulang dengan `LabelEncoder` yang tersimpan di model agar proses prediksi sesuai dengan proses training di `train.py`.

## Menjalankan

```powershell
.\.venv\Scripts\python app.py
```

Web app berjalan di:

```text
http://127.0.0.1:5001
```

Catatan: port `5000` di mesin ini sudah dipakai proses Windows `System`, sehingga aplikasi memakai port `5001`.
