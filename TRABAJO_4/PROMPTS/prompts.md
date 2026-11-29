# Registro de Consultas de Apoyo (IA) - Script NBR / dNBR

Durante el desarrollo del script en Google Earth Engine para el Parque Nacional del Río Abiseo, se utilizó Inteligencia Artificial únicamente para resolver dudas puntualizadas de sintaxis y enmascaramiento de bandas:

## 1. Corrección de máscara de nubes y sombras en Landsat 8/9 (`QA_PIXEL`)
* **Consulta realizada:** "¿Cómo filtrar nubes, sombras de nubes y cirros usando operaciones de bits en la banda `QA_PIXEL` de Landsat 8/9 Colección 2 Nivel 2 en Google Earth Engine, y cuáles son sus factores de escala para reflectancia?"
* **Uso en el código:** Se aplicó en la función `maskLandsat` utilizando los bits 2, 3 y 4 y los factores oficiales (`* 0.0000275 - 0.2`) para limpiar las escenas posteriores al incendio.

## 2. Fusión de colecciones Landsat 8 y Landsat 9
* **Consulta realizada:** "Tengo dos colecciones importadas en GEE (`imageCollection2` de Landsat 8 e `imageCollection3` de Landsat 9), ¿cómo las uno en una sola variable antes de aplicar el filtro de fechas y la mediana?"
* **Uso en el código:** Se utilizó el método `.merge()` para combinar ambas colecciones y reducir los vacíos por nubosidad en la zona de estudio.
