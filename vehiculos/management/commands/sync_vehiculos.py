# tu_app/management/commands/sync_vehiculos.py

from django.core.management.base import BaseCommand
from vehiculos.utils import obtener_y_guardar_datos  # Asegúrate que esté en utils o ajusta ruta

class Command(BaseCommand):
    help = 'Sincroniza e inserta/actualiza los vehículos desde las APIs'

    def handle(self, *args, **kwargs):
        resultado = obtener_y_guardar_datos()

        self.stdout.write(self.style.SUCCESS('Proceso terminado'))
        self.stdout.write(f"Status: {resultado['status']}")
        self.stdout.write(f"Mensaje: {resultado['mensaje']}")
        self.stdout.write(f"Registros creados: {resultado['registros_creados']}")
        self.stdout.write(f"Registros actualizados: {resultado['registros_actualizados']}")
        self.stdout.write(f"Registros omitidos: {resultado['registros_omitidos']}")

        if resultado['errores']:
            self.stdout.write(self.style.WARNING("Errores:"))
            for err in resultado['errores']:
                self.stdout.write(f"  - {err}")
