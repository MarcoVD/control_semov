import requests
import json
from .models import Vehiculo, LogVehiculo, HistorialVehiculo
from datetime import datetime
from collections import Counter
from urllib.parse import urlparse
from django.http import JsonResponse
from django.views.decorators.http import require_GET

# 🎯 Mapeo de URLs (o dominios) a tipo de proveedor
URL_FORMAT_MAP = {
    "webapi.lokusmx.net": "formato1",
    "webapi.etacticomx.com": "formato1",
    "plataforma.rastreotruck.com:10220": "formato2",
    #"plataforma.rastreotruck.com:10210": "formato_rastreotruck_10210",
    "www.app.semovi.mextrackgps.com.mx": "formato3",
}


def obtener_formato_por_url(url):
    dominio = urlparse(url).netloc.lower()
    return URL_FORMAT_MAP.get(dominio)

def normalizar_datos(item, formato=None):
    if formato == "formato1":
        return {
            'NombreProveedor': item.get('Provider'),
            'IDEmpresa': 0,
            'Empresa': item.get('CompanyName'),
            'Ruta': item.get('RouteName'),
            'Fecha': item.get('Date'),
            'Hora': item.get('Time'),
            'VIN': item.get('VIN'),
            'EcoNumero': item.get('EconomicNumber'),
            'Placa': item.get('VehiculePlate'),
            'IMEI': item.get('imei'),
            'Latitud': item.get('Latitude'),
            'Longitud': item.get('Longitude'),
            'Altitud': item.get('Altitude'),
            'Velocidad': item.get('Speed'),
            'Direccion': 0,
            'BotonPanico': item.get('PanicButton'),
            'UrlCamara': item.get('UrlCamera'),
            'TipodeUnidad': '',
            'Marca': '',
            'Submarca': '',
            'Fechamodelo': '',
            'Zona': '',
            'Delegacion': '',
            'Municipio': '',
            'Numconsesion': '',
            'CartaEqui': '',
            'FechaIns': '',
            'FechaVen': '',
            'Activo': True,
        }
    elif formato == "formato2":
        try:
            direccion = float(item.get('Direccion', 0))
        except (ValueError, TypeError):
            direccion = 0

        return {
            'NombreProveedor': item.get('proveedor'),
            'IDEmpresa': item.get('IDEmpresa'),
            'Empresa': '',  # No viene en los datos
            'Ruta': item.get('NombreRuta'),
            'Fecha': item.get('Fecha'),
            'Hora': item.get('Hora'),
            'VIN': item.get('serialvin'),
            'EcoNumero': item.get('NumeroEconomico'),
            'Placa': item.get('Placa'),
            'IMEI': item.get('IMEI'),
            'Latitud': item.get('Latitud'),
            'Longitud': item.get('Longitud'),
            'Altitud': item.get('Altitud'),
            'Velocidad': item.get('Velocidad'),
            'Direccion': direccion,
            'BotonPanico': item.get('boton'),
            'UrlCamara': '',  # No viene
            'TipodeUnidad': '',
            'Marca': '',
            'Submarca': '',
            'Fechamodelo': '',
            'Zona': '',
            'Delegacion': '',
            'Municipio': '',
            'Numconsesion': '',
            'CartaEqui': '',
            'FechaIns': '',
            'FechaVen': '',
            'Activo': item.get('Activo', True),
        }
    if formato == "formato3":
        try:
            direccion = float(item.get('Direction', 0))
        except (ValueError, TypeError):
            direccion = 0

        return {
            'NombreProveedor': item.get('Provider'),
            'IDEmpresa': 0,
            'Empresa': item.get('CompanyName'),
            'Ruta': item.get('RouteName'),
            'Fecha': item.get('Date'),
            'Hora': item.get('Time'),
            'VIN': item.get('VIN'),
            'EcoNumero': item.get('EconomicNumber'),
            'Placa': item.get('VehiculePlate') or item.get('VehiclePlate'),  # ⚠ corregido
            'IMEI': item.get('IMEI') or item.get('imei'),
            'Latitud': item.get('Latitude'),
            'Longitud': item.get('Longitude'),
            'Altitud': item.get('Altitude'),
            'Velocidad': item.get('Speed'),
            'Direccion': direccion,
            'BotonPanico': item.get('PanicButton'),
            'UrlCamara': item.get('UrlCamera'),
            'TipodeUnidad': '',
            'Marca': '',
            'Submarca': '',
            'Fechamodelo': '',
            'Zona': '',
            'Delegacion': '',
            'Municipio': '',
            'Numconsesion': '',
            'CartaEqui': '',
            'FechaIns': '',
            'FechaVen': '',
            'Activo': True,
        }
    elif formato == "formato_rastreotruck_10210":
        try:
            direccion = float(item.get('Direccion', 0))
        except (ValueError, TypeError):
            direccion = 0

        return {
            'NombreProveedor': item.get('NombreProveedor'),
            'IDEmpresa': item.get('IDEmpresa'),
            'Empresa': item.get('Empresa'),
            'Ruta': item.get('Ruta'),
            'Fecha': item.get('Fecha'),
            'Hora': item.get('Hora'),
            'VIN': item.get('VIN'),
            'EcoNumero': item.get('EcoNumero'),
            'Placa': item.get('Placa'),
            'IMEI': item.get('IMEI'),
            'Latitud': item.get('Latitud'),
            'Longitud': item.get('Longitud'),
            'Altitud': item.get('Altitud'),
            'Velocidad': item.get('Velocidad'),
            'Direccion': direccion,
            'BotonPanico': item.get('BotonPanico'),
            'UrlCamara': item.get('UrlCamara'),
            'TipodeUnidad': item.get('TipodeUnidad'),
            'Marca': item.get('Marca'),
            'Submarca': item.get('Submarca'),
            'Fechamodelo': '',  # No está en los datos
            'Zona': item.get('Zona'),
            'Delegacion': item.get('Delegacion'),
            'Municipio': item.get('Municipio'),
            'Numconsesion': item.get('Numconsesion'),
            'CartaEqui': item.get('CartaEqui'),
            'FechaIns': item.get('FechaIns'),
            'FechaVen': item.get('FechaVen'),
            'Activo': item.get('Activo', 1),
        }
        
    return item  # Sin cambios si no se reconoce el formato

def parse_fecha(fecha_str):
    if not fecha_str or fecha_str.strip() == "":
        return datetime(1999, 1, 1).date()
    for fmt in ("%d/%m/%Y", "%d/%m/%y", "%Y-%m-%d"):
        try:
            return datetime.strptime(fecha_str, fmt).date()
        except (ValueError, TypeError):
            continue
    return datetime(1999, 1, 1).date()


def obtener_y_guardar_datos():
    urls = [
        #AUTOTRANSPORTES SAN PEDRO SANTA CLARA KM20 S.A. DE C.V.
        "https://api.service24gps.com/smv?k=0277",
        #CPD & JUGA SA DE CV
        "http://movilidadapi.cpdjuga.com.mx:8084/CpdNuevoProtocolo/NuevoApi",
        #DISTRIBUIDORA MEDIGOB
        "https://api.service24gps.com/smv?k=18559",
        #Sustenta Satelital
        "http://semovi.susa21.webmaps.com.mx/",
        #TRINIUM
        "https://v4.triniumgps.com/index.php?request=gps&data=positions&type=JSON2",
        #Grupo Sizedel s.a de c.v
        "http://50.21.190.184:8084/DashcamAPI/DashcamAPIv1",
        #VIONYK
        "https://semovi.vionyk.com/?k=k366199",
        #DTVAX Mexico
        "https://www.dtvax.net/evows/api.php?method=getInfo&token=cXNEzR6v3vf5",
        #MILOGPS
        "http://74.208.124.204:81/api/vehicles",
        "http://198.71.55.170/api/vehicles",
        #AvlLogic
        "http://201.131.96.142/avl_semovi.php",
        #LOCMEX
        "https://gpslocmex.com/WSGetAllUnits/UJyAnGMKNVQFyqlixhL3cjuLKHQ2jgN8",
        #Rastreotruck
        #"https://plataforma.rastreotruck.com:10210/devices/351",
        "https://plataforma.rastreotruck.com:10220/devices/351",
        #Lokus Location System S.A. de C.V.
        "http://webapi.lokusmx.net/getdatos",
        #Equipo Tactico
        "http://webapi.etacticomx.com/getdata",
        #MEXTRACK GPS
        "http://www.app.semovi.mextrackgps.com.mx/v1/vehiclesAndGps",
        #D&D SOLUCIONES INTEGRALES
        "http://187.190.81.251:8081/DYDApiJson/DYDApiJson",
        #GPS Alfa Control
        "http://167.86.83.112:8080/webApi/public/api/getDevice/status",
        #Clarisoft SA de CV
        "http://cms.videoseguridad.mx:81/Servicios/EstatusVehiculos_json.php",
    ]

    registros_creados = 0
    registros_actualizados = 0
    registros_omitidos = 0
    errores_globales = []

    def limpiar_campo(valor):
        if isinstance(valor, str):
            return valor.replace('\x00', '').replace('\u0000', '').strip()
        return valor

    def limpiar_texto_json(texto):
        return texto.replace('\u0000', '').replace('\x00', '')

    for url in urls:
        try:
            response = requests.get(url, timeout=60)
            response.raise_for_status()

            # Limpiar bytes NUL del contenido
            clean_bytes = response.content.replace(b'\x00', b'')

            # Decodificar y limpiar texto
            text = clean_bytes.decode("utf-8-sig", errors="replace")
            text = limpiar_texto_json(text)

            if '\u0000' in text:
                errores_globales.append(f"{url} contenía caracteres \\u0000")

            try:
                datos = json.loads(text)
            except json.JSONDecodeError as e:
                errores_globales.append(f"JSON inválido desde {url} - {str(e)}")
                try:
                    domain = urlparse(url).netloc.replace('.', '_').replace(':', '_')
                    with open(f"json_error_{domain}.txt", "w", encoding="utf-8") as f:
                        f.write(text)
                except Exception as save_err:
                    errores_globales.append(f"No se pudo guardar JSON inválido de {url}: {save_err}")
                continue

            if not isinstance(datos, list) or not all(isinstance(i, dict) for i in datos):
                errores_globales.append(f"Formato inesperado en {url}: se esperaba lista de objetos JSON.")
                continue

            formato = obtener_formato_por_url(url)

            vins = [limpiar_campo(normalizar_datos(item, formato).get('VIN')) for item in datos]
            imeis = [limpiar_campo(normalizar_datos(item, formato).get('IMEI')) for item in datos]
            vin_repetidos = [vin for vin, count in Counter(vins).items() if vin and count > 1]
            imei_repetidos = [imei for imei, count in Counter(imeis).items() if imei and count > 1]

            if vin_repetidos:
                errores_globales.append(f"[{url}] VINs duplicados: {', '.join(vin_repetidos)}")
            if imei_repetidos:
                errores_globales.append(f"[{url}] IMEIs duplicados: {', '.join(imei_repetidos)}")

            for item in datos:
                item = normalizar_datos(item, formato)

                vin = limpiar_campo(item.get('VIN'))
                imei = limpiar_campo(item.get('IMEI'))

                fecha = parse_fecha(item.get('Fecha'))
                fecha_ins = parse_fecha(item.get('FechaIns'))
                fecha_ven = parse_fecha(item.get('FechaVen'))

                try:
                    hora = datetime.strptime(item.get('Hora', '00:00:00'), "%H:%M:%S").time()
                except Exception:
                    hora = None

                datos_actualizados = {
                    'nombre_proveedor': limpiar_campo(item.get('NombreProveedor')),
                    'id_empresa': item.get('IDEmpresa'),
                    'empresa': limpiar_campo(item.get('Empresa')),
                    'ruta': limpiar_campo(item.get('Ruta')),
                    'fecha': fecha,
                    'hora': hora,
                    'vin': vin,
                    'eco_numero': limpiar_campo(item.get('EcoNumero')),
                    'placa': limpiar_campo(item.get('Placa')),
                    'imei': imei,
                    'latitud': item.get('Latitud'),
                    'longitud': item.get('Longitud'),
                    'altitud': item.get('Altitud'),
                    'velocidad': item.get('Velocidad'),
                    'direccion': item.get('Direccion'),
                    'boton_panico': item.get('BotonPanico'),
                    'url_camara': limpiar_campo(item.get('UrlCamara')),
                    'tipo_de_unidad': limpiar_campo(item.get('TipodeUnidad')),
                    'marca': limpiar_campo(item.get('Marca')),
                    'submarca': limpiar_campo(item.get('Submarca')),
                    'fechamodelo': limpiar_campo(item.get('Fechamodelo')),
                    'zona': limpiar_campo(item.get('Zona')),
                    'delegacion': limpiar_campo(item.get('Delegacion')),
                    'municipio': limpiar_campo(item.get('Municipio')),
                    'num_concesion': limpiar_campo(item.get('Numconsesion')),
                    'carta_equi': limpiar_campo(item.get('CartaEqui')),
                    'fecha_ins': fecha_ins,
                    'fecha_ven': fecha_ven,
                }

                # Procesar campo activo
                raw_activo = item.get('Activo', True)
                if isinstance(raw_activo, str):
                    valor_activo = raw_activo.strip().lower() in ['true', '1', 'yes']
                elif isinstance(raw_activo, int):
                    valor_activo = raw_activo == 1
                elif isinstance(raw_activo, bool):
                    valor_activo = raw_activo
                else:
                    valor_activo = False
                datos_actualizados['activo'] = '1' if valor_activo else '0'

                # Actualizar sólo si VIN + IMEI coinciden juntos
                vehiculo = Vehiculo.objects.filter(vin=vin, imei=imei).first()

                if vehiculo:
                    hubo_cambios = False
                    for campo, nuevo_valor in datos_actualizados.items():
                        if campo == 'activo':
                            continue
                        valor_anterior = getattr(vehiculo, campo, None)
                        if valor_anterior != nuevo_valor:
                            setattr(vehiculo, campo, nuevo_valor)
                            hubo_cambios = True
                    if hubo_cambios:
                        vehiculo.save()
                        registros_actualizados += 1
                    else:
                        registros_omitidos += 1

                    if datos_actualizados.get('latitud') and datos_actualizados.get('longitud') and hora:
                        HistorialVehiculo.objects.create(
                            vehiculo=vehiculo,
                            vin=vehiculo.vin,
                            latitud=datos_actualizados.get('latitud'),
                            longitud=datos_actualizados.get('longitud'),
                            año=fecha.year,
                            mes=fecha.month,
                            dia=fecha.day,
                            hora=hora.hour,
                            minuto=hora.minute,
                            segundo=hora.second
                        )
                else:
                    # Crear siempre, aunque vin o imei sea vacío, nulo o duplicado
                    vehiculo_nuevo = Vehiculo.objects.create(**datos_actualizados)
                    registros_creados += 1

                    if datos_actualizados.get('latitud') and datos_actualizados.get('longitud') and hora:
                        HistorialVehiculo.objects.create(
                            vehiculo=vehiculo_nuevo,
                            vin=vehiculo_nuevo.vin,
                            latitud=datos_actualizados.get('latitud'),
                            longitud=datos_actualizados.get('longitud'),
                            año=fecha.year,
                            mes=fecha.month,
                            dia=fecha.day,
                            hora=hora.hour,
                            minuto=hora.minute,
                            segundo=hora.second
                        )

        except requests.RequestException as e:
            errores_globales.append(f"Error al obtener datos de {url}: {str(e)}")

    return {
        "creados": registros_creados,
        "actualizados": registros_actualizados,
        "omitidos": registros_omitidos,
        "errores": errores_globales,
    }

@require_GET
def consumir_api(request):
    try:
        resultado = obtener_y_guardar_datos()

        # Determinar estado según errores
        status = "ok" if not resultado.get("errores") else "warning"

        return JsonResponse({
            "mensaje": "Consumo completado",
            "status": status,
            "registros_creados": resultado.get("creados", 0),
            "registros_actualizados": resultado.get("actualizados", 0),
            "registros_omitidos": resultado.get("omitidos", 0),
            "errores": resultado.get("errores", [])
        })

    except Exception as e:
        return JsonResponse({
            "mensaje": "Error inesperado durante el consumo de la API",
            "error": str(e),
            "status": "error"
        }, status=500)