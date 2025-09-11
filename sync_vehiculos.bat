@echo off
cd C:\Users\AlejandroM\Desktop\descarga_datos
call venv\Scripts\activate.bat
python manage.py sync_vehiculos
