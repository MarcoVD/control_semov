from django.db import models

# Create your models here.
class empresas(models.Model):
    nombre_empresa = models.CharField(max_length=100, blank=True, null=True)


class municipios(models.Model):
    nombre_municipio = models.CharField(max_length=100, blank=True, null=True)
    catalogo_delegacion = models.ForeignKey('delegaciones', on_delete=models.PROTECT)

class delegaciones(models.Model):
    nombre_municipio = models.CharField(max_length=100, blank=True, null=True)
    catalogo_zona = models.ForeignKey('zonas', on_delete=models.PROTECT)

class zonas(models.Model):
    nombre_zona = models.CharField(max_length=100, blank=True, null=True)

class tipos_vehiculos(models.Model):
    nombre_tipo_vehiculo = models.CharField(max_length=100, blank=True, null=True)