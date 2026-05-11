<!DOCTYPE html>
<html lang="id">
<head>
    <meta charset="UTF-8">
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
            <form action="process.php" method="POST">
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
                                <option value="0">Citrus</option>
                                <option value="1" selected>Corn (Jagung)</option>
                                <option value="2">Rice</option>
                                <option value="3">Vegetable</option>
                                <option value="4">Wheat</option>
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
                            <label class="form-label small">Suhu (°C)</label>
                            <input type="number" step="0.01" class="form-control form-control-sm" name="Temperature" value="28.5" required>
                        </div>
                        <div class="mb-3">
                            <label class="form-label small">Evapotranspirasi</label>
                            <input type="number" step="0.01" class="form-control form-control-sm" name="Evapotranspiration" value="5.2" required>
                        </div>
                        <div class="mb-3">
                            <label class="form-label small">Kec. Angin (m/s)</label>
                            <input type="number" step="0.01" class="form-control form-control-sm" name="Wind_Speed" value="3.5" required>
                        </div>
                        <div class="mb-3">
                            <label class="form-label small">Kelembapan (%)</label>
                            <input type="number" step="0.01" class="form-control form-control-sm" name="Humidity" value="78.0" required>
                        </div>
                    </div>

                    <div class="col-md-4">
                        <h5>Profil Tanah</h5>
                        <div class="mb-3">
                            <label class="form-label small">pH Tanah (Wajar: 6-7)</label>
                            <input type="number" step="0.01" class="form-control form-control-sm" name="Soil_pH" value="6.5" required>
                        </div>
                        <div class="mb-3">
                            <label class="form-label small">Karbon Organik (%)</label>
                            <input type="number" step="0.01" class="form-control form-control-sm" name="Soil_Organic_Carbon" value="1.2" required>
                        </div>
                        <div class="mb-3">
                            <label class="form-label small">Total Nitrogen</label>
                            <input type="number" step="0.01" class="form-control form-control-sm" name="Total_Nitrogen" value="140.0" required>
                        </div>
                        <div class="mb-3">
                            <label class="form-label small">Fosfor (P)</label>
                            <input type="number" step="0.01" class="form-control form-control-sm" name="Available_Phosphorus" value="35.0" required>
                        </div>
                        <div class="mb-3">
                            <label class="form-label small">Kalium (K)</label>
                            <input type="number" step="0.01" class="form-control form-control-sm" name="Available_Potassium" value="250.0" required>
                        </div>
                        <div class="mb-3">
                            <label class="form-label small">Kepadatan (g/cm³)</label>
                            <input type="number" step="0.01" class="form-control form-control-sm" name="Bulk_Density" value="1.35" required>
                        </div>
                        <div class="mb-3">
                            <label class="form-label small">Kelembapan Tanah</label>
                            <select class="form-select form-select-sm" name="Soil_Moisture_Level">
                                <option value="0">Low</option>
                                <option value="1" selected>Medium</option>
                                <option value="2">High</option>
                            </select>
                        </div>
                    </div>
                </div>

                <div class="d-grid mt-4">
                    <button type="submit" class="btn btn-success">Jalankan Analisis Python &raquo;</button>
                </div>
            </form>
        </div>
    </div>
</div>
</body>
</html>