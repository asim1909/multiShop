@echo off
echo Installing dependencies...
pip install Django==4.2.7 Pillow==10.1.0

echo.
echo Creating database...
python manage.py makemigrations
python manage.py migrate

echo.
echo Setup complete!
echo.
echo Now run: python manage.py createsuperuser
echo Then run: python manage.py runserver
pause
