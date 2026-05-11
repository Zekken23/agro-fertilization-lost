from __future__ import annotations

import traceback
from typing import Any
import os

import joblib
import pandas as pd
from flask import Flask, jsonify, render_template_string, request


MODEL_PATH = "xgboost_fertilizer_model.pkl"
PORT = int(os.environ.get("FLASK_PORT", "5001"))

app = Flask(__name__)

FORM_TEMPLATE = """
<!DOCTYPE html>
<html lang="id">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <title>Sistem Prediksi Pemupukan</title>
    <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.0/dist/css/bootstrap.min.css" rel="stylesheet">
</head>
<body class="bg-light">
<div class="container mt-5 mb-5">
    <div class="card shadow-lg border-0 rounded-lg">
        <div class="card-header bg-success text-white text-center py-3">
            <h3 class="mb-0">Simulasi Risiko Kehilangan Pupuk</h3>
        </div>
        <div class="card-body p-4">
            {% if error %}
            <div class="alert alert-danger">{{ error }}</div>
            {% endif %}
            <form action="/predict-form" method="POST">
                <div class="row">
                    <div class="col-md-4">
                        <h5>Praktik Pertanian</h5>
                        <div class="mb-3">
                            <label class="form-label small">Dosis (kg/ha)</label>
                            <input type="number" step="0.01" class="form-control form-control-sm" name="Application_Rate" value="150.0" required>
                        </div>
                        <div class="mb-3">
                            <label class="form-label small">Volume Air (mm)</label>
                            <input type="number" step="0.01" class="form-control form-control-sm" name="Water_Amount" value="30.5" required>
                        </div>
                        <div class="mb-3">
                            <label class="form-label small">Jenis Tanaman</label>
                            <select class="form-select form-select-sm" name="Crop_Type">
                                <option value="Citrus">Citrus</option>
                                <option value="Corn" selected>Corn (Jagung)</option>
                                <option value="Rice">Rice</option>
                                <option value="Vegetable">Vegetable</option>
                                <option value="Wheat">Wheat</option>
                            </select>
                        </div>
                        <div class="mb-3">
                            <label class="form-label small">Tahap Pertumbuhan</label>
                            <select class="form-select form-select-sm" name="Growth_Stage">
                                <option value="Initial">Initial</option>
                                <option value="Mid" selected>Mid</option>
                                <option value="Late">Late</option>
                            </select>
                        </div>
                        <div class="mb-3">
                            <label class="form-label small">Jenis Pupuk</label>
                            <select class="form-select form-select-sm" name="Fertilizer_Type">
                                <option value="NK">NK</option>
                                <option value="NPK" selected>NPK</option>
                                <option value="Organic">Organic</option>
                                <option value="PK">PK</option>
                                <option value="Urea">Urea</option>
                            </select>
                        </div>
                        <div class="mb-3">
                            <label class="form-label small">Metode Aplikasi</label>
                            <select class="form-select form-select-sm" name="Application_Method">
                                <option value="Broadcast" selected>Broadcast</option>
                                <option value="Drip">Drip</option>
                                <option value="Foliar">Foliar</option>
                            </select>
                        </div>
                        <div class="mb-3">
                            <label class="form-label small">Tipe Lapisan Pupuk</label>
                            <select class="form-select form-select-sm" name="Coating_Type">
                                <option value="Biochar">Biochar</option>
                                <option value="Controlled_Release">Controlled Release</option>
                                <option value="Normal" selected>Normal</option>
                            </select>
                        </div>
                    </div>

                    <div class="col-md-4">
                        <h5>Kondisi Cuaca</h5>
                        <div class="mb-3">
                            <label class="form-label small">Curah Hujan (mm)</label>
                            <input type="number" step="0.01" class="form-control form-control-sm" name="Rainfall" value="60.0" required>
                        </div>
                        <div class="mb-3">
                            <label class="form-label small">Suhu (C)</label>
                            <input type="number" step="0.01" class="form-control form-control-sm" name="Temperature" value="28.5" required>
                        </div>
                        <div class="mb-3">
                            <label class="form-label small">Evapotranspirasi</label>
                            <input type="number" step="0.01" class="form-control form-control-sm" name="Evapotranspiration" value="5.2" required>
                        </div>
                        <div class="mb-3">
                            <label class="form-label small">Tipe Irigasi</label>
                            <select class="form-select form-select-sm" name="Irrigation_Type">
                                <option value="Drip">Drip</option>
                                <option value="Flood">Flood</option>
                                <option value="Sprinkler" selected>Sprinkler</option>
                            </select>
                        </div>
                    </div>

                    <div class="col-md-4">
                        <h5>Profil Tanah</h5>
                        <div class="mb-3">
                            <label class="form-label small">Jenis Tanah</label>
                            <select class="form-select form-select-sm" name="Soil_Type">
                                <option value="Clay">Clay</option>
                                <option value="Loamy" selected>Loamy</option>
                                <option value="Sandy">Sandy</option>
                            </select>
                        </div>
                        <div class="mb-3">
                            <label class="form-label small">Karbon Organik (%)</label>
                            <input type="number" step="0.01" class="form-control form-control-sm" name="Soil_Organic_Carbon" value="1.2" required>
                        </div>
                        <div class="mb-3">
                            <label class="form-label small">Kalium (K)</label>
                            <input type="number" step="0.01" class="form-control form-control-sm" name="Available_Potassium" value="250.0" required>
                        </div>
                        <div class="mb-3">
                            <label class="form-label small">Kelembapan Tanah</label>
                            <select class="form-select form-select-sm" name="Soil_Moisture_Level">
                                <option value="Low">Low</option>
                                <option value="Medium" selected>Medium</option>
                                <option value="High">High</option>
                            </select>
                        </div>
                    </div>
                </div>

                <div class="d-grid mt-4">
                    <button type="submit" class="btn btn-success">Jalankan Analisis</button>
                </div>
            </form>
        </div>
    </div>
</div>
</body>
</html>
"""

RESULT_TEMPLATE = """
<!DOCTYPE html>
<html lang="id">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <title>Hasil Analisis</title>
    <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.0/dist/css/bootstrap.min.css" rel="stylesheet">
</head>
<body class="bg-light">
<div class="container mt-5">
    <div class="card shadow-lg border-0">
        <div class="card-body text-center p-5">
            <h6 class="text-muted text-uppercase mb-3">Analisis Mesin XGBoost</h6>
            <div class="alert alert-{{ analysis.warna }} py-4 mb-4">
                <h2 class="fw-bold mb-0">{{ analysis.tingkat_risiko }}</h2>
            </div>
            <div class="text-start bg-light p-4 rounded border">
                <h6 class="fw-bold text-secondary mb-2">Rekomendasi Tindakan:</h6>
                <p class="mb-0 fs-5">{{ analysis.saran }}</p>
            </div>
            <a href="/" class="btn btn-outline-dark mt-4">&larr; Kembali</a>
        </div>
    </div>
</div>
</body>
</html>
"""


def load_model() -> dict[str, Any]:
    model_data = joblib.load(MODEL_PATH)
    required_keys = {"model", "features", "encoders"}
    missing_keys = required_keys.difference(model_data)
    if missing_keys:
        raise RuntimeError(f"Model file tidak lengkap. Key hilang: {sorted(missing_keys)}")
    return model_data


model_data = load_model()
model = model_data["model"]
features = list(model_data["features"])
encoders = model_data["encoders"]
feature_lookup = {feature.strip().lower(): feature for feature in features}


def generate_analysis(pred_class: int) -> dict[str, str]:
    if pred_class == 2:
        return {
            "tingkat_risiko": "RISIKO TINGGI",
            "warna": "danger",
            "saran": (
                "Risiko pencucian hara sangat besar. Evaluasi ulang dosis aplikasi. "
                "Tunda pemupukan saat curah hujan tinggi atau gunakan pupuk berlapis "
                "(controlled release)."
            ),
        }
    if pred_class == 1:
        return {
            "tingkat_risiko": "RISIKO SEDANG",
            "warna": "warning text-dark",
            "saran": (
                "Terdapat potensi kehilangan nutrisi moderat. Pantau curah hujan dan "
                "sesuaikan volume air irigasi agar tidak terjadi limpasan permukaan."
            ),
        }
    return {
        "tingkat_risiko": "RISIKO RENDAH",
        "warna": "success",
        "saran": (
            "Kondisi lahan relatif ideal. Kombinasi cuaca, profil tanah, dan dosis "
            "pemupukan mendukung efisiensi penggunaan pupuk."
        ),
    }


def normalize_payload(payload: dict[str, Any]) -> dict[str, Any]:
    normalized = {str(key).strip().lower(): value for key, value in payload.items()}
    missing = [feature for feature in features if feature.strip().lower() not in normalized]
    if missing:
        raise ValueError(f"Fitur wajib belum dikirim: {missing}")

    row: dict[str, Any] = {}
    for clean_feature, original_feature in feature_lookup.items():
        row[original_feature] = normalized[clean_feature]
    return row


def encode_category(feature: str, value: Any, encoder: Any) -> int:
    if isinstance(value, str):
        clean_value = value.strip()
        class_lookup = {str(label).lower(): label for label in encoder.classes_}
        matched_label = class_lookup.get(clean_value.lower())
        if matched_label is None:
            allowed = [str(label) for label in encoder.classes_]
            raise ValueError(f"Nilai tidak valid untuk {feature}: {value}. Pilihan: {allowed}")
        return int(encoder.transform([matched_label])[0])

    encoded_value = int(value)
    if encoded_value < 0 or encoded_value >= len(encoder.classes_):
        allowed_range = f"0 sampai {len(encoder.classes_) - 1}"
        raise ValueError(f"Kode kategori {feature} harus berada pada rentang {allowed_range}")
    return encoded_value


def encode_row(row: dict[str, Any]) -> pd.DataFrame:
    encoded_row: dict[str, float | int] = {}
    for feature in features:
        value = row[feature]
        encoder = encoders.get(feature)
        encoded_row[feature] = encode_category(feature, value, encoder) if encoder else float(value)
    return pd.DataFrame([encoded_row], columns=features)


def predict_from_payload(payload: dict[str, Any]) -> tuple[int, dict[str, str]]:
    row = normalize_payload(payload)
    input_data = encode_row(row)
    prediction_class = int(model.predict(input_data)[0])
    return prediction_class, generate_analysis(prediction_class)


@app.get("/")
def index():
    return render_template_string(FORM_TEMPLATE)


@app.get("/health")
def health():
    return jsonify({"status": "ok", "features": features})


@app.post("/predict")
def predict():
    try:
        payload = request.get_json(silent=True)
        if not isinstance(payload, dict):
            return jsonify({"status": "error", "message": "Body request harus berupa JSON object"}), 400

        prediction_class, analysis = predict_from_payload(payload)

        return jsonify(
            {
                "status": "success",
                "prediction_class": prediction_class,
                "analisis": analysis,
            }
        )
    except Exception as exc:
        print("===== ERROR TERJADI =====")
        print(traceback.format_exc())
        return jsonify({"status": "error", "message": str(exc)}), 400


@app.post("/predict-form")
def predict_form():
    try:
        payload = request.form.to_dict()
        _, analysis = predict_from_payload(payload)
        return render_template_string(RESULT_TEMPLATE, analysis=analysis)
    except Exception as exc:
        print("===== ERROR TERJADI =====")
        print(traceback.format_exc())
        return render_template_string(FORM_TEMPLATE, error=str(exc)), 400


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=PORT, debug=True)
