# Kaggle Setup Script for Global Superstore Dataset
# This script configures Kaggle credentials and attempts to download the dataset

# Set your Kaggle credentials
$kaggleUsername = "kalakrit"
$kaggleKey = "KGAT_11cbc76251c30632d68a75235bc240d3"

# Create .kaggle directory
$kagglePath = "$env:USERPROFILE\.kaggle"
if (-not (Test-Path $kagglePath)) {
    mkdir $kagglePath | Out-Null
}

# Create kaggle.json
$kaggleConfig = @{
    "username" = $kaggleUsername
    "key" = $kaggleKey
}
$kaggleConfig | ConvertTo-Json | Out-File -FilePath "$kagglePath\kaggle.json" -Encoding UTF8 -Force

Write-Host "Kaggle credentials configured successfully!" -ForegroundColor Green

# Set environment variables for this session
$env:KAGGLE_USERNAME = $kaggleUsername
$env:KAGGLE_KEY = $kaggleKey

# Try to download the dataset
$dataPath = "$PSScriptRoot\Data"
cd $dataPath

Write-Host "Attempting to download Global Superstore dataset..." -ForegroundColor Yellow

# Try multiple dataset names
$datasetNames = @(
    "yorkyong/global-superstore-dataset",
    "linshang/global-superstore-data",
    "apoorvaappz/global-superstore-dataset"
)

foreach ($dataset in $datasetNames) {
    try {
        Write-Host "Trying: $dataset" -ForegroundColor Cyan
        kaggle datasets download -d $dataset
        Write-Host "Success with $dataset!" -ForegroundColor Green
        
        # Extract the zip file
        $zipFile = dir *.zip | Select-Object -First 1
        if ($zipFile) {
            Expand-Archive $zipFile.FullName -DestinationPath . -Force
            Remove-Item $zipFile.FullName
            Write-Host "Dataset extracted successfully!" -ForegroundColor Green
        }
        break
    }
    catch {
        Write-Host "Failed: $dataset" -ForegroundColor Red
        continue
    }
}

Write-Host "`nSetup complete! Your data files should now be in $dataPath" -ForegroundColor Green
