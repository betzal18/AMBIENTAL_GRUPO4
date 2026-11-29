# Registro de Uso de Inteligencia Artificial

---

## 1. Herramientas Empleadas y Alcance Ético
Durante noviembre de 2026 se empleó **Perplexity** como asistente técnico de apoyo para optimizar el procesamiento estadístico en Python, validar metadatos bajo principios FAIR y revisar la coherencia de tablas. Todas las cifras oficiales fueron extraídas directamente por el equipo desde los reportes de **Geobosques (MINAM–PNCBMCC)** y verificadas manualmente antes de su inclusión. *(Otras herramientas como ChatGPT, Claude y Gemini fueron consultadas únicamente a nivel de documentación técnica, sin emplearse en la generación de resultados).*

---

## 2. Registro de Consultas Técnicas (Prompts)

### Prompt 1: Estructuración de reglas de curaduría y trazabilidad FAIR
* **Objetivo:** Definir controles automáticos de calidad de datos sin alterar las cifras oficiales publicadas por Geobosques.
* **Instrucción proporcionada:**
  > "Tengo una base de datos transcrita de Geobosques (2001–2023) sobre pérdida de bosque húmedo amazónico en el Perú. Necesito estructurar un flujo de curaduría reproducible bajo principios FAIR que documente la procedencia de los datos, verifique duplicados y registre incidencias sin modificar las magnitudes originales."
* **Aplicación en el trabajo:** Se definieron las reglas de transformación (T1–T7) y la matriz de auditoría documental.

### Prompt 2: Generación de script estadístico y gráficos en Python
* **Objetivo:** Automatizar el cálculo de indicadores descriptivos, tendencia lineal (OLS) y concentración territorial (`CR3` y `CR5`).
* **Instrucción proporcionada:**
  > "Escribe un script en Python usando pandas, numpy y matplotlib para analizar dos tablas: la serie nacional anual de pérdida de bosque (2001–2023) y los cortes departamentales de 2020 y 2023. El código debe calcular la pendiente OLS centrada en 2012, hacer una prueba de sensibilidad excluyendo el año 2020, calcular los índices CR3 y CR5 por año y exportar los resultados a CSV, gráficos PNG y un libro de Excel."
* **Aplicación en el trabajo:** Se obtuvo la base del archivo `script_curaduria_bosque_amazonico.py`, el cual fue ajustado por el equipo para conservar la discrepancia de `-1 ha` en 2020 sin imputarla.

### Prompt 3: Delimitación metodológica sobre estimación de carbono
* **Objetivo:** Asegurar rigor técnico al discutir el vínculo entre pérdida de cobertura boscosa y bonos de carbono.
* **Instrucción proporcionada:**
  > "Contrasta los requisitos metodológicos de GHG Protocol, Gold Standard y Verra (VCS VM0048) frente a una base de datos que únicamente contiene hectáreas anuales agregadas de pérdida de bosque. ¿Qué limitaciones técnicas impiden convertir directamente esas hectáreas en toneladas de carbono o créditos?"
* **Aplicación en el trabajo:** Se elaboró la matriz de brechas metodológicas, estableciendo explícitamente que el estudio evalúa superficies de pérdida y no estima reservas ni secuestro neto de carbono.

### Prompt 4: Verificación de formato y consistencia de referencias
* **Objetivo:** Comprobar la correspondencia entre las tablas generadas por el script y el texto del informe final.
* **Instrucción proporcionada:**
  > "Revisa la coherencia numérica entre el resumen estadístico exportado por el script en Python y las tablas del informe final, verificando que todas las unidades (hectáreas y porcentajes) y las citas en formato APA 7.ª edición estén correctamente vinculadas."
* **Aplicación en el trabajo:** Se corrigieron inconsistencias de redondeo y se validaron manualmente los enlaces y DOI de las 30 referencias bibliográficas.

---

## 3. Validación Humana y Decisiones Críticas del Equipo
* **Contraste con fuentes oficiales:** El equipo verificó cada registro frente a los reportes institucionales del MINAM–PNCBMCC y comprobó la vigencia de todos los enlaces y DOI.
* **Integridad de datos (Discrepancia 2020):** Se decidió conservar la diferencia de `-1 ha` entre la suma departamental (`203,271 ha`) y el total nacional (`203,272 ha`) de 2020, documentándola como incidencia en lugar de alterarla.
* **Rigor ambiental:** Se descartó realizar conversiones aproximadas a emisiones o créditos de carbono al no contar con factores de emisión locales ni estratificación de biomasa.
