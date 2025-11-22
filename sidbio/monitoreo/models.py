from django.db import models

class Camion(models.Model):
    fecha_hora = models.DateTimeField()
    camion_id = models.CharField(max_length=50)
    empresa = models.CharField(max_length=100)
    tipo_camion = models.CharField(max_length=50)
    energia_cargada_kwh = models.FloatField()
    punto_carga = models.CharField(max_length=50)
    tipo_carga = models.CharField(max_length=100, null=True, blank=True)
    distancia_estimada_km = models.FloatField()
    
    # Campos calculados automáticamente
    emisiones_diesel_kg = models.FloatField(editable=False, default=0)
    emisiones_ev_kg = models.FloatField(editable=False, default=0)
    co2_mitigado_kg = models.FloatField(editable=False, default=0)

    def save(self, *args, **kwargs):
        # A) Calculo emisiones de un camion diesel
        self.emisiones_diesel_kg = self.distancia_estimada_km * 0.3 * 2.68

        # B) Emisiones del camion electrico / hibrido
        self.emisiones_ev_kg = self.energia_cargada_kwh * 0.05

        # C) CO2 mitigado
        self.co2_mitigado_kg = self.emisiones_diesel_kg - self.emisiones_ev_kg

        super().save(*args, **kwargs)
        
    # Métodos útiles para mostrar en templates
    def emisiones_diesel_estimadas(self):
        return self.emisiones_diesel_kg

    def emisiones_ev(self):
        return self.emisiones_ev_kg

    def co2_mitigado(self):
        return self.co2_mitigado_kg
    
    def __str__(self):
        return f"{self.camion_id} - {self.empresa}"
