# Evaluación de Incendios Forestales en el Parque Nacional del Río Abiseo (NBR y dNBR)

Script geoespacial en **Google Earth Engine (JavaScript)** y análisis cartográfico para determinar la extensión y severidad de los incendios forestales ocurridos en 2024 dentro del **Parque Nacional del Río Abiseo (PNRA)**, San Martín, Perú.

* **Universidad:** Universidad Nacional Federico Villarreal (UNFV) — Ingeniería Ambiental
* **Asignatura:** Tesis I | **Docente:** Ing. Cuya Matos, Oscar Alejandro (2026)

## Estructura de la Carpeta
* `/Scripts/calculo_nbr_dnbr_abiseo.js`: Código fuente en JavaScript listo para ejecutar en GEE Code Editor.
* `/Prompts/bitacora_prompts.md`: Registro de instrucciones y ajustes realizados con IA.
* `/Documentacion`: Informe técnico de sistematización del script y tesis en formato PDF.

## Flujo Metodológico del Script
1. **Delimitación espacial:** Carga del polígono oficial del ANP Río Abiseo (SERNANP / WDPA).
2. **Preprocesamiento Sentinel-2:** Enmascaramiento de nubes (`QA60`) y cálculo de NBR previo (`B8`, `B12`).
3. **Fusión Landsat 8/9 C2 L2:** Filtrado de nubes/sombras (`QA_PIXEL`) y calibración radiométrica para periodos previo (`01/06/2024 – 18/09/2024`) y posterior (`20/09/2024 – 31/01/2025`).
4. **Severidad dNBR:** Cálculo algebraico (`NBR_antes - NBR_despues`) y clasificación visual de severidad.
