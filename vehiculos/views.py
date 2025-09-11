from django.http import JsonResponse
from .utils import obtener_y_guardar_datos
from .models import Vehiculo
from catalogos.models import empresas, zonas, municipios, delegaciones, tipos_vehiculos
from django.shortcuts import render
from datetime import date
from django.db.models import Q

def vista_mapa(request):
    lista_empresas = empresas.objects.exclude(nombre_empresa__isnull=True).exclude(nombre_empresa__exact='').order_by('nombre_empresa').distinct('nombre_empresa')
    municipios_list = municipios.objects.all()
    delegaciones_list = delegaciones.objects.all()
    zonas_list = zonas.objects.all()
    tipos_list = tipos_vehiculos.objects.all()

    return render(request, "mapa.html", {
        'empresas': lista_empresas,
        'municipios': municipios_list,
        'delegaciones': delegaciones_list,
        'zonas': zonas_list,
        'tipos': tipos_list
    })

def obtener_delegaciones(request):
    zona_ids = request.GET.getlist('zonas[]')
    delegas = delegaciones.objects.filter(catalogo_zona_id__in=zona_ids)
    data = [{'id': d.id, 'nombre': d.nombre_municipio} for d in delegas]
    return JsonResponse(data, safe=False)

def obtener_municipios(request):
    delegacion_ids = request.GET.getlist('delegaciones[]')
    munis = municipios.objects.filter(catalogo_delegacion_id__in=delegacion_ids)
    data = [{'id': m.id, 'nombre': m.nombre_municipio} for m in munis]
    return JsonResponse(data, safe=False)

def consumir_api(request):
    resultado = obtener_y_guardar_datos()

    if resultado["status"] == "error":
        return JsonResponse(resultado, status=400)
    
    return JsonResponse(resultado)

#def api_vehiculos(request):
#    hoy = date.today()
    
    # Filtrar vehículos que tengan la fecha de hoy y velocidad mayor a 0
    #vehiculos = Vehiculo.objects.filter(fecha=hoy, velocidad__gt=0)
    #vehiculos = Vehiculo.objects.filter(fecha=hoy)
#    vehiculos = Vehiculo.objects.all()

#    data = []
#    for v in vehiculos:
#        data.append({
#            "placa": v.placa,
#            "latitud": v.latitud,
#            "longitud": v.longitud,
#            "velocidad": v.velocidad,
#            "vin": v.vin,
#            "hora_ubicacion": f"{v.fecha} {v.hora}"
#        })
    
#    return JsonResponse(data, safe=False)

def api_vehiculos(request):
    hoy = date.today()

    empresa_nombre = request.GET.get("empresa")
    municipios = request.GET.getlist("municipios")
    delegaciones = request.GET.getlist("delegaciones")
    zonas = request.GET.getlist("zonas")
    tipos_vehiculos = request.GET.getlist("tipos_vehiculos")
    transmitir_hoy = request.GET.get("transmitiendo_hoy") in ["1", "true", "True"]

    vehiculos = Vehiculo.objects.all()

    if empresa_nombre:
        vehiculos = vehiculos.filter(empresa__icontains=empresa_nombre)

    if municipios:
        q_mun = Q()
        for m in municipios:
            q_mun |= Q(municipio__icontains=m)
        vehiculos = vehiculos.filter(q_mun)

    if delegaciones:
        q_del = Q()
        for d in delegaciones:
            q_del |= Q(delegacion__icontains=d)
        vehiculos = vehiculos.filter(q_del)

    if zonas:
        q_zon = Q()
        for z in zonas:
            q_zon |= Q(zona__icontains=z)
        vehiculos = vehiculos.filter(q_zon)

    if tipos_vehiculos:
        q_tip = Q()
        for t in tipos_vehiculos:
            q_tip |= Q(tipo_de_unidad__icontains=t)
        vehiculos = vehiculos.filter(q_tip)
    
    if transmitir_hoy:
        vehiculos = vehiculos.filter(fecha=hoy)

    data = []
    vin_vistos = set()

    for v in vehiculos:
        if not v.vin or v.vin in vin_vistos:
            continue
        vin_vistos.add(v.vin)

        data.append({
            "nombre_proveedor": v.nombre_proveedor,
            "empresa": v.empresa,
            "ruta": v.ruta,
            "hora_ubicacion": f"{v.fecha} {v.hora}",
            "vin": v.vin,
            "eco_numero": v.eco_numero,
            "placa": v.placa,
            "imei": v.imei,
            "latitud": v.latitud,
            "longitud": v.longitud,
            "velocidad": v.velocidad,
            "url_camara": v.url_camara,
            "tipo_de_unidad": v.tipo_de_unidad,
            "marca": v.marca,
            "submarca": v.submarca,
            "fechamodelo": v.fechamodelo,
            "delegacion": v.delegacion,
            "zona": v.zona,
            "municipio": v.municipio,
            "num_concesion": v.num_concesion,
        })

    return JsonResponse(data, safe=False)