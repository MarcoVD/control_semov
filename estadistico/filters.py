# filters.py
import django_filters
from django import forms
from vehiculos.models import Vehiculo
from catalogos.models import empresas, zonas, delegaciones, municipios, tipos_vehiculos


class VehiculoFilter(django_filters.FilterSet):
    zona = django_filters.MultipleChoiceFilter(
        label='Zona',
        field_name='zona',
        widget=forms.CheckboxSelectMultiple,
        choices=lambda: [
            (z.nombre_zona, z.nombre_zona)
            for z in zonas.objects.exclude(nombre_zona__isnull=True).exclude(nombre_zona__exact='')
        ]
    )

    delegacion = django_filters.MultipleChoiceFilter(
        label='Delegación',
        field_name='delegacion',
        widget=forms.CheckboxSelectMultiple,
        choices=lambda: [
            (d.nombre_municipio, d.nombre_municipio)
            for d in delegaciones.objects.exclude(nombre_municipio__isnull=True).exclude(nombre_municipio__exact='')
        ]
    )

    municipio = django_filters.MultipleChoiceFilter(
        label='Municipio',
        field_name='municipio',
        widget=forms.CheckboxSelectMultiple,
        choices=lambda: [
            (m.nombre_municipio, m.nombre_municipio)
            for m in municipios.objects.exclude(nombre_municipio__isnull=True).exclude(nombre_municipio__exact='')
        ]
    )

    tipo_de_unidad = django_filters.MultipleChoiceFilter(
        label='Tipo de Unidad',
        field_name='tipo_de_unidad',
        widget=forms.CheckboxSelectMultiple,
        choices=lambda: [
            (t.nombre_tipo_vehiculo, t.nombre_tipo_vehiculo)
            for t in tipos_vehiculos.objects.exclude(nombre_tipo_vehiculo__isnull=True).exclude(nombre_tipo_vehiculo__exact='')
        ]
    )

    class Meta:
        model = Vehiculo
        fields = ['zona', 'delegacion', 'municipio', 'tipo_de_unidad']