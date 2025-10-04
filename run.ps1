# Usage: .\run.ps1

# Check if virtual environment is active
if (-not $env:VIRTUAL_ENV) {
    Write-Host "Activating virtual environment..."
    .venv\Scripts\Activate.ps1
}

# Run main
Write-Host "Running src\main.py..."
python src\main.py