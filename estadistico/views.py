from django.shortcuts import render
from catalogos.models import zonas, delegaciones, municipios, tipos_vehiculos

def dashboard_view(request):
    zonas_list = zonas.objects.all()
    delegaciones_list = delegaciones.objects.all()
    municipios_list = municipios.objects.all()
    tipos_list = tipos_vehiculos.objects.all()

    filtros_seleccionados = {
        'zona': request.GET.getlist('zona'),
        'delegacion': request.GET.getlist('delegacion'),
        'municipio': request.GET.getlist('municipio'),
        'tipo': request.GET.getlist('tipo'),
    }

    context = {
        'zonas': zonas_list,
        'delegaciones': delegaciones_list,
        'municipios': municipios_list,
        'tipos': tipos_list,
        'filtros_seleccionados': filtros_seleccionados,
    }
    return render(request, 'dashboard.html', context)
