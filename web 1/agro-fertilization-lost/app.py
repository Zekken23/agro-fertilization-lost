from flask import Flask, request, jsonify
import joblib
import pandas as pd
import traceback

app = Flask(__name__)

# Load model dan fitur
try:
    model_data = joblib.load('xgboost_fertilizer_model.pkl')
    model = model_data['model']
    features = model_data['features']
    print("✅ Model berhasil di-load!")
except Exception as e:
    print("❌ Gagal load model:", e)

# Fungsi Analisis
def generate_analysis(pred_class):
    if pred_class == 2:
        return {
            "tingkat_risiko": "RISIKO TINGGI",
            "warna": "danger",
            "saran": "Risiko pencucian hara sangat besar! Evaluasi ulang dosis aplikasi Anda. Sangat disarankan untuk menunda pemupukan jika curah hujan tinggi atau gunakan pelapis pupuk (Controlled Release)."
        }
    elif pred_class == 1:
        return {
            "tingkat_risiko": "RISIKO SEDANG",
            "warna": "warning text-dark",
            "saran": "Terdapat potensi kehilangan nutrisi moderat. Pantau kondisi curah hujan dan sesuaikan volume air irigasi agar tidak terjadi limpasan permukaan (run-off)."
        }
    else:
        return {
            "tingkat_risiko": "RISIKO RENDAH",
            "warna": "success",
            "saran": "Kondisi lahan sangat ideal. Kombinasi cuaca, profil tanah, dan dosis pemupukan sudah mendukung efisiensi maksimal. Lanjutkan praktik presisi ini!"
        }

@app.route('/predict', methods=['POST'])
def predict():
    try:
        data = request.get_json()
        input_data = pd.DataFrame([data])
        
        # 1. Bersihkan nama kolom dari PHP (huruf kecil semua & buang spasi)
        input_data.columns = input_data.columns.str.strip().str.lower()
        
        # 2. Bersihkan nama fitur asli model XGBoost (huruf kecil semua & buang spasi)
        clean_features = [str(f).strip().lower() for f in features]
        
        # 3. Pengecekan ketat: Apakah ada fitur yang belum dikirim PHP?
        missing_cols = [col for col in clean_features if col not in input_data.columns]
        if missing_cols:
            return jsonify({'status': 'error', 'message': f'Ada data yang belum dikirim dari form PHP: {missing_cols}'})
            
        # 4. Susun urutan data persis seperti kemauan model
        input_data = input_data[clean_features]
        
        # 5. Kembalikan nama aslinya yang sensitif huruf besar/kecil untuk XGBoost
        input_data.columns = features
        
        # 6. Eksekusi Prediksi
        prediction_class = int(model.predict(input_data)[0])
        
        # 7. Ambil Analisis
        hasil_analisis = generate_analysis(prediction_class)
        
        return jsonify({
            'status': 'success',
            'prediction_class': prediction_class,
            'analisis': hasil_analisis 
        })

    except Exception as e:
        # Ini akan mencetak error SANGAT DETAIL di terminal VS Code
        error_detail = traceback.format_exc()
        print("===== ERROR TERJADI =====")
        print(error_detail)
        return jsonify({'status': 'error', 'message': str(e)})

if __name__ == '__main__':
    app.run(debug=True, port=5000)