<?php
if ($_SERVER["REQUEST_METHOD"] == "POST") {
    
    // Tangkap data
    $input_data = array(
        "Application_Rate"      => floatval($_POST['Application_Rate']),
        "Rainfall"              => floatval($_POST['Rainfall']),
        "Soil_Organic_Carbon"   => floatval($_POST['Soil_Organic_Carbon']),
        "Temperature"           => floatval($_POST['Temperature']),
        "Soil_pH"               => floatval($_POST['Soil_pH']),
        "Total_Nitrogen"        => floatval($_POST['Total_Nitrogen']),
        "Available_Phosphorus"  => floatval($_POST['Available_Phosphorus']),
        "Available_Potassium"   => floatval($_POST['Available_Potassium']),
        "Water_Amount"          => floatval($_POST['Water_Amount']),
        "Evapotranspiration"    => floatval($_POST['Evapotranspiration']),
        "Wind_Speed"            => floatval($_POST['Wind_Speed']),
        "Humidity"              => floatval($_POST['Humidity']),
        "Bulk_Density"          => floatval($_POST['Bulk_Density']),
        "Crop_Type"             => intval($_POST['Crop_Type']),
        "Soil_Moisture_Level"   => intval($_POST['Soil_Moisture_Level'])
    );

    $json_data = json_encode($input_data);
    
    // Tembak API
    $ch = curl_init('http://127.0.0.1:5000/predict');
    curl_setopt($ch, CURLOPT_RETURNTRANSFER, true);
    curl_setopt($ch, CURLOPT_POST, true);
    curl_setopt($ch, CURLOPT_POSTFIELDS, $json_data);
    curl_setopt($ch, CURLOPT_HTTPHEADER, array('Content-Type: application/json'));
    
    $response = curl_exec($ch);
    $http_code = curl_getinfo($ch, CURLINFO_HTTP_CODE);
    curl_close($ch);

    // Default Error Message
    $status_title = "ERROR KONEKSI";
    $status_color = "secondary";
    $advice = "Pastikan Python API berjalan.";

    if ($http_code == 200) {
        $result = json_decode($response, true);
        if ($result['status'] == 'success') {
            // LANGSUNG BACA HASIL ANALISIS DARI PYTHON!
            $status_title = $result['analisis']['tingkat_risiko'];
            $status_color = $result['analisis']['warna'];
            $advice       = $result['analisis']['saran'];
        } else {
            $advice = "Error Python: " . $result['message'];
        }
    }
} else {
    header("Location: index.php");
    exit();
}
?>

<!DOCTYPE html>
<html lang="id">
<head>
    <meta charset="UTF-8">
    <title>Hasil Analisis</title>
    <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.0/dist/css/bootstrap.min.css" rel="stylesheet">
</head>
<body class="bg-light">
<div class="container mt-5">
    <div class="card shadow-lg border-0">
        <div class="card-body text-center p-5">
            <h6 class="text-muted text-uppercase mb-3">Analisis Mesin XGBoost</h6>
            
            <div class="alert alert-<?php echo $status_color; ?> py-4 mb-4">
                <h2 class="fw-bold mb-0"><?php echo $status_title; ?></h2>
            </div>
            
            <div class="text-start bg-light p-4 rounded border">
                <h6 class="fw-bold text-secondary mb-2">Rekomendasi Tindakan:</h6>
                <p class="mb-0 fs-5"><?php echo $advice; ?></p>
            </div>

            <a href="index.php" class="btn btn-outline-dark mt-4">&larr; Kembali</a>
        </div>
    </div>
</div>
</body>
</html>