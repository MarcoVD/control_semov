    const WMS_URL = 'http://10.10.90.103:8080/geoserver/edomex/wms';
    const TYPE_DELEG         = 'edomex:delegaciones_12';
    const TYPE_DELEG_BORDER  = 'edomex:delegaciones_border';
    const TYPE_MPIO_INTERNAL = 'edomex:delegaciones_mpios_internal_border';

    const edoMexBounds = L.latLngBounds([18.9, -100.6], [20.2, -98.5]);

    const DELEG_NAMES = [
      'ATLACOMULCO','ZUMPANGO','ECATEPEC','CUAUTITLÁN','NAUCALPAN','TOLUCA',
      'TEXCOCO','VALLE DE BRAVO','NEZAHUALCÓYOTL','CHALCO','IXTAPAN DE LA SAL','TEJUPILCO'
    ];

    const map = L.map('map', {
      center: edoMexBounds.getCenter(),
      zoom: 9,
      minZoom: 4,
      worldCopyJump: true
    });

    // Hacemos que el mapa esté accesible globalmente
    window.map = map;
    window.marcadores = {};

    const osm = L.tileLayer('https://tile.openstreetmap.org/{z}/{x}/{y}.png', {
      maxZoom: 19, attribution: '&copy; OpenStreetMap contributors'
    }).addTo(map);

    L.control.scale().addTo(map);
    document.getElementById('fit').addEventListener('click', () => map.fitBounds(edoMexBounds));
    map.fitBounds(edoMexBounds);

    const delegFill = L.tileLayer.wms(WMS_URL, {
      layers: TYPE_DELEG, format: 'image/png', transparent: true, version: '1.1.1', styles: 'delegaciones_12_fill'
     });
    const delegBorder = L.tileLayer.wms(WMS_URL, {
      layers: TYPE_DELEG_BORDER, format: 'image/png', transparent: true, version: '1.1.1', styles: 'delegaciones_12_border'
    });
    const mpioInternal = L.tileLayer.wms(WMS_URL, {
      layers: TYPE_MPIO_INTERNAL, format: 'image/png', transparent: true, version: '1.1.1'
    });

    const limite = L.tileLayer.wms(WMS_URL, {
      layers: 'edomex:edomex_limite_raw', styles: 'edomex_fill',
      format: 'image/png', transparent: true, version: '1.1.1'
    });
    const municipiosBorder = L.tileLayer.wms(WMS_URL, {
      layers: 'edomex:municipios_agg',
      format: 'image/png', transparent: true, version: '1.1.1', styles:'municipiosFill'
  });
    const dz1 = L.tileLayer.wms(WMS_URL, {
      layers: 'edomex:dz1_raw', styles: 'DZ1_fill',
      format: 'image/png', transparent: true, version: '1.1.1'
    });
    const dz2 = L.tileLayer.wms(WMS_URL, {
      layers: 'edomex:dz2_raw', styles: 'DZ2_fill',
      format: 'image/png', transparent: true, version: '1.1.1'
    });
    const dz3 = L.tileLayer.wms(WMS_URL, {
      layers: 'edomex:dz3_raw', styles: 'DZ3_fill',
      format: 'image/png', transparent: true, version: '1.1.1'
    });
    const dz4 = L.tileLayer.wms(WMS_URL, {
      layers: 'edomex:dz4_raw', styles: 'DZ4_fill',
      format: 'image/png', transparent: true, version: '1.1.1'
    });
    const mexibus_l1 = L.tileLayer.wms(WMS_URL, {
      layers: 'edomex:mexibus_l1_raw', styles: 'mexibus_l1_fill',
      format: 'image/png', transparent: true, version: '1.1.1'
    });
    const mexibus_l2 = L.tileLayer.wms(WMS_URL, {
      layers: 'edomex:mexibus_l2_raw', styles: 'mexibus_l2_fill',
      format: 'image/png', transparent: true, version: '1.1.1'
    });
    const mexibus_l3 = L.tileLayer.wms(WMS_URL, {
      layers: 'edomex:mexibus_l3_raw', styles: 'mexibus_l3_fill',
      format: 'image/png', transparent: true, version: '1.1.1'
    });
    const mexibus_l4 = L.tileLayer.wms(WMS_URL, {
      layers: 'edomex:mexibus_l4_raw', styles: 'mexibus_l4_fill',
      format: 'image/png', transparent: true, version: '1.1.1'
    });
    const 	mexicable_l1 = L.tileLayer.wms(WMS_URL, {
      layers: 'edomex:mexicable_l_1_raw', styles: "mexicable_l1_fill",
      format: 'image/png', transparent: true, version: '1.1.1'
    });
    const 	mexicable_l2 = L.tileLayer.wms(WMS_URL, {
      layers: 'edomex:mexicable_l_2_raw', styles: "mexicable_l2_fill",
      format: 'image/png', transparent: true, version: '1.1.1'
    });


    // Orden de dibujo sugerido
    delegFill.setZIndex(300);
    mpioInternal.setZIndex(400);
    delegBorder.setZIndex(500);
    // Vías y Mexibús sobre el resto si quieres:
    municipiosBorder.setZIndex(600);
    mexibus_l1.setZIndex(650);
    mexibus_l2.setZIndex(650);
    mexibus_l3.setZIndex(650);
    mexibus_l4.setZIndex(650);

    mexicable_l1.setZIndex(650);
    mexicable_l2.setZIndex(650);

    // ================== Dropdown Delegaciones (CQL_FILTER) ==================
    const chkDeleg = document.getElementById('chkDeleg');
    const selCount = document.getElementById('selCount');
    const selected = new Set();

    for (let i = 1; i <= 12; i++) {
      const id = 'chkDel' + i;
      const item  = document.createElement('div'); item.className = 'form-check m-0';
      const input = document.createElement('input');
      input.className = 'form-check-input'; input.type = 'checkbox'; input.id = id; input.value = String(i);
      const label = document.createElement('label');
      label.className = 'form-check-label'; label.setAttribute('for', id);
      label.textContent = `${String(i).padStart(2,'0')} - ${DELEG_NAMES[i-1]}`;
      item.appendChild(input); item.appendChild(label); chkDeleg.appendChild(item);

      input.addEventListener('change', () => {
        if (input.checked) selected.add(i); else selected.delete(i);
        selCount.textContent = selected.size;
        applyDelegFilter();
      });
    }

    document.getElementById('allOn').addEventListener('click', () => {
      selected.clear();
      for (let i = 1; i <= 12; i++) {
        selected.add(i);
        document.getElementById('chkDel' + i).checked = true;
      }
      selCount.textContent = selected.size;
      applyDelegFilter();
    });

    document.getElementById('allOff').addEventListener('click', () => {
      selected.clear();
      for (let i = 1; i <= 12; i++) document.getElementById('chkDel' + i).checked = false;
      selCount.textContent = selected.size;
      applyDelegFilter();
    });

    function applyDelegFilter() {
      if (selected.size === 0) {
        [delegFill, delegBorder, mpioInternal].forEach(lyr => lyr.setParams({ CQL_FILTER: null }));
        if (map.hasLayer(delegFill))   map.removeLayer(delegFill);
        if (map.hasLayer(delegBorder)) map.removeLayer(delegBorder);
        if (map.hasLayer(mpioInternal)) map.removeLayer(mpioInternal);
        return;
      }
      const list = Array.from(selected).sort((a,b)=>a-b).join(',');
      const cql = `delegacion IN (${list})`;
      [delegFill, delegBorder, mpioInternal].forEach(lyr => lyr.setParams({ CQL_FILTER: cql }));
      if (!map.hasLayer(delegFill))   map.addLayer(delegFill);
      if (!map.hasLayer(delegBorder)) map.addLayer(delegBorder);
      if (!map.hasLayer(mpioInternal)) map.addLayer(mpioInternal);
    }

    // ================== Dropdown Capas (toggler de capas varias) ==================
    const LAYERS = [
      { key:'limite',     label:'Contorno Estado de México', layer: limite },
      { key:'municipiosBorder',   label:'Contorno Municipios', layer: municipiosBorder },
      { key:'dz1',        label:'DZ1', layer: dz1,},
      { key:'dz2',        label:'DZ2', layer: dz2 },
      { key:'dz3',        label:'DZ3', layer: dz3 },
      { key:'dz4',        label:'DZ4', layer: dz4 },
      { key:'mex1',       label:'Mexibús Línea 1', layer: mexibus_l1 },
      { key:'mex2',       label:'Mexibús Línea 2', layer: mexibus_l2 },
      { key:'mex3',       label:'Mexibús Línea 3', layer: mexibus_l3 },
      { key:'mex4',       label:'Mexibús Línea 4', layer: mexibus_l4 },

      { key:'mex5',       label:'Mexicable Línea 1', layer: mexicable_l1 },
      { key:'mex6',       label:'Mexicable Línea 2', layer: mexicable_l2 },

      { key:'delegFill',  label:'Delegaciones (relleno)', layer: delegFill },
      { key:'delegBord',  label:'Delegaciones (contorno)', layer: delegBorder },
    ];
    const chkLayers = document.getElementById('chkLayers');

    // Crear checks de capas (todas apagadas al inicio)
    LAYERS.forEach(({key, label, layer}) => {
      const id = 'ly_' + key;
      const item  = document.createElement('div'); item.className = 'form-check m-0';
      const input = document.createElement('input');
      input.className = 'form-check-input'; input.type = 'checkbox'; input.id = id;
      const lbl = document.createElement('label');
      lbl.className = 'form-check-label'; lbl.setAttribute('for', id); lbl.textContent = label;
      item.appendChild(input); item.appendChild(lbl); chkLayers.appendChild(item);

      input.addEventListener('change', () => {
        if (input.checked) {
          if (!map.hasLayer(layer)) map.addLayer(layer);
        } else {
          if (map.hasLayer(layer)) map.removeLayer(layer);
        }
      });
    });

    // Botones Todas/Ninguna para Capas
    document.getElementById('layersOn').addEventListener('click', () => {
      LAYERS.forEach(({key, layer}) => {
        const el = document.getElementById('ly_' + key);
        el.checked = true;
        if (!map.hasLayer(layer)) map.addLayer(layer);
      });
    });
    document.getElementById('layersOff').addEventListener('click', () => {
      LAYERS.forEach(({key, layer}) => {
        const el = document.getElementById('ly_' + key);
        el.checked = false;
        if (map.hasLayer(layer)) map.removeLayer(layer);
      });
    });

    // Integración con actualizarVehiculos después de inicializar todo
    document.addEventListener('DOMContentLoaded', function () {
        if (typeof actualizarVehiculos === 'function') {
            document.getElementById('empresaSelect').addEventListener('change', actualizarVehiculos);
            document.getElementById('transmitiendoHoy').addEventListener('change', actualizarVehiculos);
            setInterval(actualizarVehiculos, 3000);
            actualizarVehiculos(); // primera carga
        } else {
            console.warn('La función actualizarVehiculos no está definida aún.');
        }
    });