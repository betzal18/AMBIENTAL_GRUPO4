# Registro de Consultas de Apoyo (IA) - Infraestructura Verde Patio UNFV

Durante la formulación de la propuesta de mitigación de núcleos térmicos en el patio del campus de la UNFV, se utilizó Inteligencia Artificial como soporte para sistematizar los criterios de priorización espacial, validar especies urbanas adaptadas a Lima y automatizar el análisis comparativo en Python:

## 1. Definición de matriz multicriterio de priorización (Temperatura vs. Uso)
* **Consulta realizada:** "Tengo 10 estaciones de medición térmica en un patio universitario donde 7 superan los 30 °C, pero una de ellas (P4, 30.6 °C) corresponde a escaleras de tránsito rápido con sombra parcial, mientras que otra (P7, 30.8 °C) es la cola del comedor al mediodía. ¿Cómo estructuro una matriz de decisión que combine el umbral térmico con la intensidad de permanencia para justificar técnicamente la exclusión de P4 y la priorización de P7?"
* **Aplicación en el trabajo:** Se estableció la regla de doble filtro (umbral térmico ≥ 30 °C + permanencia peatonal) reflejada en la Tabla 1 y en el script `priorizacion_nucleos_termicos_unfv.py`.

## 2. Selección de especies arbóreas para clima desértico costero (Lima)
* **Consulta realizada:** "¿Qué especies arbóreas urbanas de porte mediano, copa amplia y bajo requerimiento hídrico están validadas por SERPAR para Lima Metropolitana y qué rangos de reducción térmica reporta la literatura reciente para pavimentos fríos y dosel arbóreo?"
* **Aplicación en el trabajo:** Se seleccionó el molle costeño (*Schinus molle*) como especie principal para P2/P3, complementado con pérgolas ligeras (P1, P7) y pavimento reflectante con juntas vegetadas (P9/P10).
