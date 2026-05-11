from flask import Flask, render_template, request
import pandas as pd
import joblib

app = Flask(__name__)

# LOAD MODEL
model_data = joblib.load('xgboost_regression_model.pkl')

model = model_data['model']
selected_features = model_data['features']
encoders = model_data['encoders']


# =========================
# HOME
# =========================
@app.route('/')
def index():
    return render_template(
        'index.html',
        features=selected_features
    )


# =========================
# PREDICT
# =========================
@app.route('/predict', methods=['POST'])
def predict():

    try:

        input_data = {}

        for feature in selected_features:

            value = request.form.get(feature)

            # CEK JIKA KOSONG
            if value is None or value == "":
                value = 0

            # ENCODING
            if feature in encoders:

                le = encoders[feature]

                # HANDLE LABEL BARU
                if value not in le.classes_:
                    value = le.classes_[0]

                value = le.transform([value])[0]

            else:
                value = float(value)

            input_data[feature] = value

        input_df = pd.DataFrame([input_data])

        prediction = model.predict(input_df)[0]

        prediction = round(prediction, 2)

        return render_template(
            'index.html',
            prediction_text=f'Predicted Fertilizer Loss: {prediction}%',
            features=selected_features
        )

    except Exception as e:

        return render_template(
            'index.html',
            prediction_text=f'Error: {str(e)}',
            features=selected_features
        )


# =========================
# RUN APP
# =========================
if __name__ == '__main__':
    app.run(debug=True)