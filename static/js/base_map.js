$(document).ready(function () {
    $('.filtro-zona').change(function () {
        let zonasSeleccionadas = [];
        $('.filtro-zona:checked').each(function () {
            zonasSeleccionadas.push($(this).val());
        });

        $.ajax({
            url: '/ajax/obtener_delegaciones/',
            data: { 'zonas[]': zonasSeleccionadas },
            traditional: true,
            success: function (data) {
                $('#filtroDelegaciones').empty();

                data.forEach(function (delegacion) {
                    $('#filtroDelegaciones').append(`
                        <label>
                            <input type="checkbox" class="filtro-delegacion" value="${delegacion.id}">
                            ${delegacion.nombre}
                        </label>
                    `);
                });

                bindDelegaciones();
            }
        });
    });

    function bindDelegaciones() {
        $('.filtro-delegacion').change(function () {
            let delegacionesSeleccionadas = [];
            $('.filtro-delegacion:checked').each(function () {
                delegacionesSeleccionadas.push($(this).val());
            });

            $.ajax({
                url: '/ajax/obtener_municipios/',
                data: { 'delegaciones[]': delegacionesSeleccionadas },
                traditional: true,
                success: function (data) {
                    $('#filtroMunicipios').empty();
                    data.forEach(function (muni) {
                        $('#filtroMunicipios').append(`
                            <label>
                                <input type="checkbox" class="filtro-municipio" value="${muni.id}">
                                ${muni.nombre}
                            </label>
                        `);
                    });
                }
            });
        });
    }

    bindDelegaciones();
});

function mostrarDetalleUnidad(v) {
    const contenedor = document.getElementById('infoUnidad');
    const detalle = document.getElementById('detalleUnidad');

    detalle.innerHTML = `
        <div class="detalle-grid">
            <p><b>Tipo de unidad:</b> ${v.tipo_de_unidad}</p>
            <p><b>Empresa:</b> ${v.empresa}</p>
            <p><b>Delegación:</b> ${v.delegacion}</p>
            <p><b>Zona:</b> ${v.zona}</p>
            <p><b>Municipio:</b> ${v.municipio}</p>
            <p><b>Velocidad:</b> ${v.velocidad} km/h</p>
            <p><b>Hora:</b> ${v.hora_ubicacion}</p>
            <p><b>Número de serie:</b> ${v.vin}</p>
            <p><b>Economico:</b> ${v.eco_numero}</p>
            <p><b>Placa:</b> ${v.placa}</p>
            <p><b>IMEI:</b> ${v.imei}</p>
            <p><b>Marca:</b> ${v.marca}</p>
            <p><b>Submarca:</b> ${v.submarca}</p>
            <p><b>Modelo:</b> ${v.fechamodelo}</p>
            <p><b>Número de concesión:</b> ${v.num_concesion}</p>
        </div>
    `;
    contenedor.style.display = 'block';
}

function ocultarDetalleUnidad() {
    const contenedor = document.getElementById('infoUnidad');
    contenedor.style.display = 'none';
}

window.marcadores = window.marcadores || {};

// Función para inicializar el cluster group
function initClusterGroup() {
    if (typeof window.map !== 'undefined' && !window.clusterGroup) {
        console.log('Inicializando cluster group...');
        window.clusterGroup = L.markerClusterGroup({
            chunkedLoading: true,
            chunkInterval: 200,
            chunkDelay: 50,
            spiderfyOnMaxZoom: true,
            showCoverageOnHover: false,
            zoomToBoundsOnClick: true,
            maxClusterRadius: 80,
            disableClusteringAtZoom: 18,
            spiderfyDistanceMultiplier: 1.5,
            iconCreateFunction: function(cluster) {
                const childCount = cluster.getChildCount();
                let c = ' marker-cluster-';
                if (childCount < 10) {
                    c += 'small';
                } else if (childCount < 100) {
                    c += 'medium';
                } else {
                    c += 'large';
                }
                return new L.DivIcon({ 
                    html: '<div><span>' + childCount + '</span></div>', 
                    className: 'marker-cluster' + c, 
                    iconSize: new L.Point(40, 40) 
                });
            }
        });
        window.map.addLayer(window.clusterGroup);
        console.log('Cluster group agregado al mapa');
    } else if (window.clusterGroup) {
        console.log('Cluster group ya existe');
    } else {
        console.log('Mapa no disponible aún');
    }
}

function cargarDelegaciones(zonaIds) {
    const params = new URLSearchParams();
    zonaIds.forEach(id => params.append('zonas[]', id));

    const seleccionadas = getCheckedValues('filtro-delegacion');

    fetch('/ajax/obtener_delegaciones/?' + params.toString())
        .then(response => response.json())
        .then(data => {
            const contenedor = document.getElementById('filtroDelegaciones');
            contenedor.innerHTML = '';

            data.forEach(delegacion => {
                const valor = `${delegacion.id}|${delegacion.nombre}`;
                const label = document.createElement('label');
                label.innerHTML = `
                    <input type="checkbox" class="filtro-delegacion" value="${valor}" ${seleccionadas.includes(valor) ? 'checked' : ''}>
                    ${delegacion.nombre}
                `;
                contenedor.appendChild(label);
            });
        });
}

function cargarMunicipios(delegacionIds) {
    const params = new URLSearchParams();
    delegacionIds.forEach(id => params.append('delegaciones[]', id));

    const seleccionadas = getCheckedValues('filtro-municipio');

    fetch('/ajax/obtener_municipios/?' + params.toString())
        .then(response => response.json())
        .then(data => {
            const contenedor = document.getElementById('filtroMunicipios');
            contenedor.innerHTML = '';

            data.forEach(municipio => {
                const valor = `${municipio.id}|${municipio.nombre}`;
                const label = document.createElement('label');
                label.innerHTML = `
                    <input type="checkbox" class="filtro-municipio" value="${valor}" ${seleccionadas.includes(valor) ? 'checked' : ''}>
                    ${municipio.nombre}
                `;
                contenedor.appendChild(label);
            });
        });
}

function getCheckedValues(claseCheckbox) {
    return Array.from(document.querySelectorAll(`.${claseCheckbox}:checked`)).map(cb => cb.value);
}

function getCheckedValuesConNombres(claseCheckbox) {
    const checkboxes = document.querySelectorAll(`.${claseCheckbox}:checked`);
    const ids = [];
    const nombres = [];

    checkboxes.forEach(cb => {
        const [id, nombre] = cb.value.split('|');
        ids.push(id);
        nombres.push(nombre);
    });

    return { ids, nombres };
}

function actualizarVehiculos() {
    // Inicializar cluster group si no existe
    initClusterGroup();
    
    const empresaSeleccionada = document.getElementById('empresaSelect').value;
    const transmitirHoy = document.getElementById('transmitiendoHoy').checked;

    const municipios = getCheckedValuesConNombres('filtro-municipio');
    const delegaciones = getCheckedValuesConNombres('filtro-delegacion');
    const zonas = getCheckedValuesConNombres('filtro-zona');
    const tiposVehiculosSeleccionados = getCheckedValues('filtro-tipo');

    const params = new URLSearchParams();

    if (empresaSeleccionada) params.append('empresa', empresaSeleccionada);
    if (transmitirHoy) params.append('transmitiendo_hoy', '1');

    municipios.nombres.forEach(m => params.append('municipios', m));
    delegaciones.nombres.forEach(d => params.append('delegaciones', d));
    zonas.nombres.forEach(z => params.append('zonas', z));
    tiposVehiculosSeleccionados.forEach(t => params.append('tipos_vehiculos', t));

    const url = '/api/vehiculos/?' + params.toString();

    fetch(url)
        .then(response => response.json())
        .then(vehiculos => {
            const nuevosVIN = new Set();

            vehiculos.forEach(v => {
                const key = v.vin;
                nuevosVIN.add(key);

                if (marcadores[key]) {
                    // Actualiza marcador existente
                    marcadores[key].setLatLng([v.latitud, v.longitud]);
                    marcadores[key].setPopupContent(`
                        <b>PLACA:</b> ${v.placa}<br>
                        <b>CONCESIÓN:</b> ${v.num_concesion}<br>
                    `);
                    // Asegurar que el marcador existente esté en el cluster
                    if (!window.clusterGroup.hasLayer(marcadores[key])) {
                        window.clusterGroup.addLayer(marcadores[key]);
                    }
                } else {
                    // Crear nuevo marcador
                    const marker = L.marker([v.latitud, v.longitud]);
                    marker.bindPopup(`
                        <b>PLACA:</b> ${v.placa}<br>
                        <b>CONCESIÓN:</b> ${v.num_concesion}<br>
                    `);

                    marker.on('popupopen', () => mostrarDetalleUnidad(v));
                    marker.on('popupclose', ocultarDetalleUnidad);

                    // Agregar al cluster group en lugar del mapa directamente
                    if (window.clusterGroup) {
                        window.clusterGroup.addLayer(marker);
                        marcadores[key] = marker;
                    } else {
                        console.error('Cluster group no inicializado');
                    }
                }
            });

            // Eliminar marcadores que ya no están
            Object.keys(marcadores).forEach(key => {
                if (!nuevosVIN.has(key)) {
                    window.clusterGroup.removeLayer(marcadores[key]);
                    delete marcadores[key];
                }
            });

            // ✅ Actualizar contador total
            document.getElementById('totalUnidades').textContent = vehiculos.length;
            
            // Debug: verificar estado del cluster
            if (window.clusterGroup) {
                console.log(`Total vehículos recibidos: ${vehiculos.length}`);
                console.log(`Total marcadores en cluster: ${window.clusterGroup.getLayers().length}`);
                console.log(`Total marcadores individuales: ${Object.keys(marcadores).length}`);
            }

            // ✅ Actualizar filtros seleccionados
            mostrarFiltrosSeleccionados();
        });

    // ✅ Recargar filtros dinámicos si cambian
    cargarDelegaciones(zonas.ids);
    cargarMunicipios(delegaciones.ids);
}


// Listeners para filtros
document.getElementById('empresaSelect').addEventListener('change', actualizarVehiculos);
document.getElementById('transmitiendoHoy').addEventListener('change', actualizarVehiculos);

// Listeners para checkboxes dinámicos
['filtro-municipio', 'filtro-delegacion', 'filtro-zona', 'filtro-tipo'].forEach(className => {
    document.querySelectorAll(`.${className}`).forEach(checkbox => {
        checkbox.addEventListener('change', actualizarVehiculos);
    });
});

// Inicialización
actualizarVehiculos();
setInterval(actualizarVehiculos, 3000); // Cada 3 segundos


function mostrarFiltrosSeleccionados() {
    const zonas = getCheckedValuesConNombres('filtro-zona').nombres;
    const delegaciones = getCheckedValuesConNombres('filtro-delegacion').nombres;
    const municipios = getCheckedValuesConNombres('filtro-municipio').nombres;
    const tipos = getCheckedValues('filtro-tipo');

    const partes = [];

    if (zonas.length) partes.push(`Zonas: ${zonas.join(', ')}`);
    if (delegaciones.length) partes.push(`Delegaciones: ${delegaciones.join(', ')}`);
    if (municipios.length) partes.push(`Municipios: ${municipios.join(', ')}`);
    if (tipos.length) partes.push(`Tipos: ${tipos.join(', ')}`);

    const texto = partes.length ? ` ${partes.join(' | ')}` : '';

    document.getElementById('filtrosActivos').textContent = texto;
}

// primer commit