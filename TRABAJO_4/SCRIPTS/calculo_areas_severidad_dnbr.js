// Cargar límite del Parque Nacional del Río Abiseo
var shp_gto = ee.FeatureCollection("WCMC/WDPA/current/polygons")
                .filter(ee.Filter.eq("NAME", "Rio Abiseo"));

Map.centerObject(shp_gto, 10);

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

var landsat = ee.ImageCollection("LANDSAT/LC08/C02/T1_L2")
                .merge(ee.ImageCollection("LANDSAT/LC09/C02/T1_L2"));

// NBR antes y después del incendio
var nbrAntes = landsat.filterBounds(shp_gto)
    .filterDate('2024-06-01', '2024-09-18')
    .map(maskLandsat)
    .median()
    .clip(shp_gto)
    .normalizedDifference(['SR_B5', 'SR_B7']);

var nbrDespues = landsat.filterBounds(shp_gto)
    .filterDate('2024-09-20', '2025-01-31')
    .map(maskLandsat)
    .median()
    .clip(shp_gto)
    .normalizedDifference(['SR_B5', 'SR_B7']);

// Diferencial dNBR
var dNBR = nbrAntes.subtract(nbrDespues).rename('dNBR');

// Clasificación por rangos de severidad USGS
var rangosSeveridad = ee.Image(0)
    .where(dNBR.lt(-0.1), 1)                        // Rebrote vegetal
    .where(dNBR.gte(-0.1).and(dNBR.lt(0.1)), 2)     // Sin quemar / Estable
    .where(dNBR.gte(0.1).and(dNBR.lt(0.27)), 3)     // Severidad baja
    .where(dNBR.gte(0.27).and(dNBR.lt(0.44)), 4)    // Severidad moderada-baja
    .where(dNBR.gte(0.44).and(dNBR.lt(0.66)), 5)    // Severidad moderada-alta
    .where(dNBR.gte(0.66), 6)                       // Severidad alta
    .clip(shp_gto)
    .rename('Severidad');

Map.addLayer(rangosSeveridad, {
  min: 1,
  max: 6,
  palette: ['#1a9850', '#d9ef8b', '#ffffbf', '#fee08b', '#fc8d59', '#d73027']
}, 'Severidad Clasificada USGS');

// Cálculo de superficie afectada por categoría (hectáreas)
var areaHa = ee.Image.pixelArea().divide(10000).addBands(rangosSeveridad);

var resumenAreas = areaHa.reduceRegion({
  reducer: ee.Reducer.sum().group({
    groupField: 1,
    groupName: 'categoria_severidad'
  }),
  geometry: shp_gto.geometry(),
  scale: 30,
  maxPixels: 1e10
});

print('Superficie por nivel de severidad (ha):', resumenAreas);
