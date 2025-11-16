# MultiShop Setup Script
# Run this script to set up the database and create an admin user

Write-Host "========================================" -ForegroundColor Cyan
Write-Host "MultiShop E-Commerce Platform Setup" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""

# Check if Python is installed
Write-Host "Checking Python installation..." -ForegroundColor Yellow
try {
    $pythonVersion = python --version
    Write-Host "Found: $pythonVersion" -ForegroundColor Green
} catch {
    Write-Host "Python is not installed or not in PATH" -ForegroundColor Red
    exit 1
}

Write-Host ""
Write-Host "Step 1: Installing dependencies..." -ForegroundColor Yellow
pip install -r requirements.txt

Write-Host ""
Write-Host "Step 2: Creating database migrations..." -ForegroundColor Yellow
python manage.py makemigrations

Write-Host ""
Write-Host "Step 3: Applying migrations..." -ForegroundColor Yellow
python manage.py migrate

Write-Host ""
Write-Host "Step 4: Creating superuser account..." -ForegroundColor Yellow
Write-Host "Please enter details for the admin account:" -ForegroundColor Cyan
python manage.py createsuperuser

Write-Host ""
Write-Host "========================================" -ForegroundColor Green
Write-Host "Setup Complete!" -ForegroundColor Green
Write-Host "========================================" -ForegroundColor Green
Write-Host ""
Write-Host "To start the development server, run:" -ForegroundColor Cyan
Write-Host "    python manage.py runserver" -ForegroundColor White
Write-Host ""
Write-Host "Then open your browser to:" -ForegroundColor Cyan
Write-Host "    http://127.0.0.1:8000/" -ForegroundColor White
Write-Host ""
Write-Host "Admin panel:" -ForegroundColor Cyan
Write-Host "    http://127.0.0.1:8000/admin/" -ForegroundColor White
Write-Host ""
