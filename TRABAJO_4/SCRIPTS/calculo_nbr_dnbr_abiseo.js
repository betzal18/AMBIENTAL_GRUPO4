// Cargar límite del Parque Nacional del Río Abiseo
var shp_gto = ee.FeatureCollection("WCMC/WDPA/current/polygons")
                .filter(ee.Filter.eq("NAME", "Rio Abiseo"));

Map.addLayer(shp_gto, {color: "green"}, "ANPRioAbiseo");
Map.centerObject(shp_gto, 10);

// Función para eliminar nubes y cirros en Sentinel-2
function maskS2clouds(image) {
  var qa = image.select('QA60');
  var cloudBitMask = 1 << 10;
  var cirrusBitMask = 1 << 11;
  var mask = qa.bitwiseAnd(cloudBitMask).eq(0)
      .and(qa.bitwiseAnd(cirrusBitMask).eq(0));
  return image.updateMask(mask)
              .divide(10000)
              .copyProperties(image, ["system:time_start"]);
}

// Imagen en falso color antes del incendio (Sentinel-2)
var imageCollection = ee.ImageCollection("COPERNICUS/S2_SR_HARMONIZED");
var mosSent = imageCollection.filterBounds(shp_gto)
    .filterDate('2024-06-01', '2024-09-18')
    .filterMetadata('CLOUDY_PIXEL_PERCENTAGE', 'less_than', 30)
    .map(maskS2clouds)
    .median()
    .clip(shp_gto);

print(mosSent);
Map.addLayer(mosSent, {min: 0.0, max: 0.3, bands: ['B5', 'B6', 'B4']}, 'Sentinel-2 Antes del Incendio');

// Calcular NBR antes del incendio (Sentinel-2)
var nbr_previo = mosSent.normalizedDifference(['B8', 'B12']).rename('NBR_Antes');
print(nbr_previo);
Map.addLayer(nbr_previo, {
  min: -1,
  max: 1,
  palette: ['white', 'yellow', 'green', 'darkgreen']
}, 'NBR Antes');

// Función para enmascarar nubes y sombras en Landsat 8/9
function maskLandsat(image) {
  var qa = image.select('QA_PIXEL');
  var mask = qa.bitwiseAnd(1 << 3).eq(0)
      .and(qa.bitwiseAnd(1 << 4).eq(0))
      .and(qa.bitwiseAnd(1 << 2).eq(0));
  return image.updateMask(mask)
              .select('SR_B.*')
              .multiply(0.0000275)
              .add(-0.2)
              .copyProperties(image, ['system:time_start']);
}

// Colecciones Landsat 8 y 9
var imageCollection2 = ee.ImageCollection("LANDSAT/LC08/C02/T1_L2");
var imageCollection3 = ee.ImageCollection("LANDSAT/LC09/C02/T1_L2");
var landsat = imageCollection2.merge(imageCollection3);

// Imagen en falso color antes del incendio (Landsat 8/9)
var mosLandsat1 = landsat.filterBounds(shp_gto)
    .filterDate('2024-06-01', '2024-09-18')
    .map(maskLandsat)
    .median()
    .clip(shp_gto);

print(mosLandsat1);
Map.addLayer(mosLandsat1, {bands: ['SR_B5', 'SR_B4', 'SR_B3'], min: 0, max: 0.4}, 'Landsat 8-9 previo');

// Calcular NBR antes del incendio (Landsat 8/9)
var nbrAntesl = mosLandsat1.normalizedDifference(['SR_B5', 'SR_B7']).rename('NBR_Antes1');
print(nbrAntesl);
Map.addLayer(nbrAntesl, {
  min: -1,
  max: 1,
  palette: ['#000000', '#8B4513', '#D2B48C', '#FFFF00', '#7CFC00', '#006400']
}, 'NBR Antes_L');

// Imagen en falso color después del incendio (Landsat 8/9)
var mosLandsat = landsat.filterBounds(shp_gto)
    .filterDate('2024-09-20', '2025-01-31')
    .map(maskLandsat)
    .median()
    .clip(shp_gto);

print(mosLandsat);
Map.addLayer(mosLandsat, {bands: ['SR_B5', 'SR_B4', 'SR_B3'], min: 0, max: 0.4}, 'Landsat 8-9 libre de nubes');

// Calcular NBR después del incendio
var nbrDespues = mosLandsat.normalizedDifference(['SR_B5', 'SR_B7']).rename('NBR_Despues');
print(nbrDespues);
Map.addLayer(nbrDespues, {
  min: -1,
  max: 1,
  palette: ['#000000', '#8B4513', '#D2B48C', '#FFFF00', '#7CFC00', '#006400']
}, 'NBR Después');

// Calcular el dNBR
var dNBR = nbrAntesl.subtract(nbrDespues).rename('dNBR');
print(dNBR);
Map.addLayer(dNBR, {
  min: -0.5,
  max: 1,
  palette: ['#1a9850', '#91cf60', '#d9ef8b', '#ffffbf', '#fee08b', '#fc8d59', '#d73027', '#7f0000']
}, 'dNBR');
