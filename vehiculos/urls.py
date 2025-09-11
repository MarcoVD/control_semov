# vehiculos/urls.py

from django.urls import path
from .views import api_vehiculos, vista_mapa, obtener_delegaciones, obtener_municipios

urlpatterns = [
    path("api/vehiculos/", api_vehiculos, name="api_vehiculos"),
    path("mapa/", vista_mapa, name="vista_mapa"),
    path('ajax/obtener_delegaciones/', obtener_delegaciones, name='obtener_delegaciones'),
    path('ajax/obtener_municipios/', obtener_municipios, name='obtener_municipios'),
]
