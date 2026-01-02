Write-Host "🌍 Welcome to Global Dynamics Lab Setup" -ForegroundColor Cyan

# 1. Create Directories
Write-Host "📁 Creating folders..."
New-Item -ItemType Directory -Path "data", "visuals" -Force | Out-Null

# 2. Install Requirements
Write-Host "📦 Installing dependencies..."
pip install -r requirements.txt

# 3. Generate Data
Write-Host "🎲 Generating synthetic datasets..."
python generate_data.py

Write-Host "✅ Project is ready! Open the Jupyter Notebooks to begin." -ForegroundColor Green
