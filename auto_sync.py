# auto_sync.py

import os
import django
import time

# ✅ 1. Configurar entorno Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'conf.settings')  
# 👆 Asegúrate de que 'conf.settings' corresponde al path real de tu proyecto Django
# Por ejemplo, si tu estructura es:
# └── mi_proyecto/
#     ├── manage.py
#     ├── mi_proyecto/
#         └── settings.py
# Entonces sería:
# os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'mi_proyecto.settings')

django.setup()

# ✅ 2. Importar tu función de sincronización
from vehiculos.utils import obtener_y_guardar_datos  
# Asegúrate que `utils.py` está en `vehiculos/` y contiene `obtener_y_guardar_datos()`

# ✅ 3. Intervalo entre ejecuciones
INTERVALO_SEGUNDOS = 1  # Esto es muy rápido, considera usar 5 o 10 para evitar sobrecarga

def ejecutar_en_bucle():
    while True:
        print("🟢 Ejecutando sincronización...")
        try:
            resultado = obtener_y_guardar_datos()
            print("✅ Resultado:", resultado)
        except Exception as e:
            print("❌ Error durante la sincronización:", str(e))
        time.sleep(INTERVALO_SEGUNDOS)

if __name__ == "__main__":
    ejecutar_en_bucle()
