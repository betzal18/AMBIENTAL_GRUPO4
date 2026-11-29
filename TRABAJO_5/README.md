.# Dinámica Temporal y Concentración Departamental de la Pérdida de Bosque Húmedo Amazónico del Perú (2001–2023)

Repositorio técnico correspondiente al estudio de curaduría reproducible, calidad documental bajo principios **FAIR** y análisis estadístico de la pérdida de bosque húmedo amazónico reportada por **Geobosques (MINAM–PNCBMCC)** entre los años **2001 y 2023** (con cortes territoriales departamentales en **2020** y **2023**).

* **Universidad:** Universidad Nacional Federico Villarreal (UNFV)
* **Facultad:** Ingeniería Geográfica, Ambiental y Ecoturismo — Escuela Profesional de Ingeniería Ambiental
* **Asignatura:** Tesis I
* **Docente:** Ing. Cuya Matos, Oscar Alejandro
* **Año:** 2026

---

## Estructura de la Carpeta (`TRABAJO_5`)
* `/Scripts/script_curaduria_bosque_amazonico.py`: Código fuente en Python que ejecuta los controles de integridad, calcula los indicadores estadísticos, evalúa la concentración territorial (`CR3` y `CR5`) y exporta los resultados en CSV, gráficos PNG y Excel.
* `/Prompts/bitacora_prompts.md`: Registro ético y metodológico de las consultas de apoyo realizadas con herramientas de Inteligencia Artificial.
* `/Documentacion` *(o archivos PDF en raíz)*: Informe final del proyecto (12 apartados), sistematización del script y registro documental.

---

## Tecnologías y Bibliotecas Utilizadas
* **Lenguaje:** Python 3
* **Procesamiento y Estadística:** `pandas`, `numpy`
* **Visualización y Exportación:** `matplotlib`, `openpyxl`

### Ejecución del Script
```bash
pip install pandas numpy matplotlib openpyxl
python Scripts/script_curaduria_bosque_amazonico.py
```

---

## Resumen de Resultados Principales
* **Pérdida acumulada (2001–2023):** 3 053 353 ha (media anual de 132 754,48 ha/año).
* **Tendencia lineal (OLS):** Pendiente descriptiva de +3 714,35 ha/año ($R^2 = 0,5270$), y +3 353,26 ha/año en el análisis de sensibilidad excluyendo 2020.
* **Concentración territorial:** Los 5 departamentos con mayor pérdida (`CR5`) concentraron el **71,83 %** en 2020 y el **78,82 %** en 2023 (liderados por Ucayali, Loreto, Madre de Dios, Huánuco y San Martín).
* **Alcance metodológico:** El estudio evalúa exclusivamente superficies publicadas de pérdida de cobertura boscosa; no estima emisiones, reservas ni créditos de carbono debido a la ausencia de factores de emisión locales y estratificación de biomasa.

---

## Autoras (Grupo Ambientales)
* Arana Mayanga, Chaaron Fiorela
* Bautista Bruno, Abigail Saraía
* Bueno Salvatierra, Medalit Betzabe
* Flores Portilla, Allisson Lucia
* Limachi Musaja, Ana María
* Marcos Arrieta, Elian Keyla
* Michue Justo, Rosaura Jhoana
