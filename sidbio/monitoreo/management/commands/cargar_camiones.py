import csv
from django.core.management.base import BaseCommand
from monitoreo.models import Camion

class Command(BaseCommand):
    help = "Carga datos simulados de camiones desde CSV"

    def handle(self, *args, **kwargs):
        with open("datos_camiones_simulados.csv", newline="", encoding="utf-8") as csvfile:
            reader = csv.DictReader(csvfile)

            for row in reader:
                Camion.objects.create(
                    fecha_hora=row['fecha_hora'],
                    camion_id=row['camion_id'],
                    empresa=row['empresa'],
                    tipo_camion=row['tipo_camion'],
                    energia_cargada_kwh=row['energia_cargada_kwh'],
                    punto_carga=row['punto_carga'],
                    tipo_carga=row['tipo_carga'],
                    distancia_estimada_km=row['distancia_estimada_km']
                )

        self.stdout.write(self.style.SUCCESS("Datos cargados correctamente"))
