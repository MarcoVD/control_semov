from django.db import models

class Vehiculo(models.Model):
    nombre_proveedor = models.CharField(max_length=100, blank=True, null=True)
    id_empresa = models.IntegerField(blank=True, null=True)
    empresa = models.CharField(max_length=250, blank=True, null=True)
    ruta = models.CharField(max_length=255, blank=True, null=True)
    fecha = models.DateField()
    hora = models.TimeField()
    vin = models.CharField(max_length=50, blank=True, null=True)  # 🔄 eliminado unique=True
    eco_numero = models.CharField(max_length=50, blank=True, null=True)
    placa = models.CharField(max_length=50, blank=True, null=True)
    imei = models.CharField(max_length=50)
    latitud = models.FloatField()
    longitud = models.FloatField()
    altitud = models.FloatField(blank=True, null=True)
    velocidad = models.FloatField(blank=True, null=True)
    direccion = models.FloatField(blank=True, null=True)
    boton_panico = models.BooleanField()
    url_camara = models.URLField(max_length=1000, blank=True, null=True)
    tipo_de_unidad = models.CharField(max_length=50, blank=True, null=True)
    marca = models.CharField(max_length=50, blank=True, null=True)
    submarca = models.CharField(max_length=50, blank=True, null=True)
    fechamodelo = models.CharField(max_length=10, blank=True, null=True)
    zona = models.CharField(max_length=50, blank=True, null=True)
    delegacion = models.CharField(max_length=100, blank=True, null=True)
    municipio = models.CharField(max_length=100, blank=True, null=True)
    num_concesion = models.CharField(max_length=100, blank=True, null=True)
    activo = models.CharField(max_length=10, blank=True, null=True)
    carta_equi = models.CharField(max_length=500, blank=True, null=True)
    fecha_ins = models.DateField(blank=True, null=True)
    fecha_ven = models.DateField(blank=True, null=True)

    class Meta:
        indexes = [
            models.Index(fields=['vin', 'imei']),  # opcional pero útil
        ]

    def __str__(self):
        return f"{self.empresa or 'SIN EMPRESA'} - {self.vin or 'SIN VIN'}"


class LogVehiculo(models.Model):
    TIPO_EVENTO_CHOICES = [
        ('CREADO', 'Creado'),
        ('ACTUALIZADO', 'Actualizado'),
        ('OMITIDO', 'Omitido'),
        ('ERROR', 'Error'),
    ]

    timestamp = models.DateTimeField(auto_now_add=True)
    tabla = models.CharField(max_length=100, default='Vehiculo')
    tipo_evento = models.CharField(max_length=15, choices=TIPO_EVENTO_CHOICES)
    campo = models.CharField(max_length=100, null=True, blank=True)
    valor_anterior = models.TextField(null=True, blank=True)
    valor_nuevo = models.TextField(null=True, blank=True)
    vin = models.CharField(max_length=100, null=True, blank=True)
    fuente = models.URLField(null=True, blank=True)

    # 👇 NUEVA relación con Vehiculo
    vehiculo = models.ForeignKey('Vehiculo', on_delete=models.SET_NULL, null=True, blank=True)

    def __str__(self):
        return f"[{self.timestamp}] {self.tipo_evento} - {self.vin} - {self.campo}"
    

class HistorialVehiculo(models.Model):
       vehiculo = models.ForeignKey('Vehiculo', on_delete=models.SET_NULL, null=True, blank=True)
       vin = models.CharField(max_length=50)
       latitud = models.FloatField()
       longitud = models.FloatField()
       año = models.IntegerField()
       mes = models.IntegerField()
       dia = models.IntegerField()
       hora = models.IntegerField()
       minuto = models.IntegerField()
       segundo = models.IntegerField()
       timestamp = models.DateTimeField(auto_now_add=True)  # opcional, por orden cronológico
       def __str__(self):
           return f"{self.vin} @ {self.timestamp}"
