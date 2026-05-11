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
            <h3 class="mb-0">Sistem Klasifikasi dan Rekomendasi Pupuk Berdasarkan Profil Tanah dan Cuaca</h3>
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
                    <button type="submit" class="btn btn-success">Jalankan Analisis Python &raquo;</button>
                </div>
            </form>
        </div>
    </div>
</div>
</body>
</html>
