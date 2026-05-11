# 1. IMPORT LIBRARY YANG DIBUTUHKAN
import pandas as pd
import numpy as np
import joblib # Untuk menyimpan model
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
from sklearn.feature_selection import RFE
from sklearn.metrics import classification_report, accuracy_score
from imblearn.over_sampling import SMOTE
import xgboost as xgb

# 2. MEMUAT DATASET
# Pastikan file AgroFertilizerLoss.csv sudah di-upload ke Colab
df = pd.read_csv('AgroFertilizerLoss.csv')

# 3. MENGATASI DATA LEAKAGE & MEMBUAT KELAS TARGET (BINNING)
# Buat kategori: Rendah (<20%), Sedang (20-40%), Tinggi (>40%)
bins = [0, 20, 40, 100]
labels = [0, 1, 2] # 0: Rendah, 1: Sedang, 2: Tinggi
df['Loss_Category'] = pd.cut(df['Fertilizer_Loss_Percentage'], bins=bins, labels=labels)

# Buang kolom yang bikin bocor (data leakage) dan target aslinya
columns_to_drop = [
    'Total_Fertilizer_Loss_kg_ha',
    'Nitrogen_Loss',
    'Phosphorus_Loss',
    'Potassium_Loss',
    'Fertilizer_Loss_Percentage'
]
df = df.drop(columns=columns_to_drop)

# Hapus baris kosong jika ada
df = df.dropna()

# 4. ENCODING (MENGUBAH TEKS JADI ANGKA)
# Pisahkan fitur (X) dan target (y)
X = df.drop(columns=['Loss_Category'])
y = df['Loss_Category']

# Kita gunakan Label Encoder untuk semua kolom bertipe objek/kategori
label_encoders = {}
for column in X.select_dtypes(include=['object']).columns:
    le = LabelEncoder()
    X[column] = le.fit_transform(X[column])
    label_encoders[column] = le # Simpan untuk referensi jika butuh decoding

# 5. SPLIT DATA (TRAINING & TESTING)
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)

print("Distribusi Target SEBELUM Balancing:")
print(y_train.value_counts())

# 6. BALANCING DATA MENGGUNAKAN SMOTE
# Menyesuaikan k_neighbors karena ada kelas minoritas yang sangat kecil (hanya 3 sampel)
smote = SMOTE(random_state=42, k_neighbors=2)
X_train_smote, y_train_smote = smote.fit_resample(X_train, y_train)

print("\nDistribusi Target SESUDAH Balancing (SMOTE):")
print(y_train_smote.value_counts())

# 7. SELEKSI FITUR DENGAN RFE (Recursive Feature Elimination)
# Kita cari 15 fitur paling berpengaruh
xgb_selector = xgb.XGBClassifier(random_state=42, eval_metric='mlogloss')
rfe = RFE(estimator=xgb_selector, n_features_to_select=15, step=1)
rfe = rfe.fit(X_train_smote, y_train_smote)

# Ambil fitur yang terpilih
selected_features = X.columns[rfe.support_]
print(f"\n15 Fitur Terpilih oleh RFE:\n{list(selected_features)}")

# Filter dataset hanya menggunakan fitur yang terpilih
X_train_selected = X_train_smote[selected_features]
X_test_selected = X_test[selected_features]

# 8. TRAINING FINAL MODEL XGBOOST
final_model = xgb.XGBClassifier(
    max_depth=5,
    learning_rate=0.1,
    n_estimators=100,
    random_state=42,
    eval_metric='mlogloss'
)
final_model.fit(X_train_selected, y_train_smote)

# 9. EVALUASI MODEL
y_pred = final_model.predict(X_test_selected)
print("\n=== Laporan Evaluasi Model ===")
print("Akurasi:", accuracy_score(y_test, y_pred))
print(classification_report(y_test, y_pred, target_names=['Rendah', 'Sedang', 'Tinggi']))

# 10. VISUALISASI FEATURE IMPORTANCE
plt.figure(figsize=(10,6))
xgb.plot_importance(final_model, importance_type='weight', max_num_features=15)
plt.title("Feature Importance - XGBoost Classifier")
plt.show()

# 11. EXPORT MODEL UNTUK DASHBOARD PHP NANTI
# Kita simpan model dan nama fitur yang dibutuhkan
model_data = {
    'model': final_model,
    'features': list(selected_features),
    'encoders': label_encoders
}

joblib.dump(model_data, 'xgboost_fertilizer_model.pkl')
print("\nModel berhasil disimpan sebagai 'xgboost_fertilizer_model.pkl'!")