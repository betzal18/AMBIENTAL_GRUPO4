# Desarrollo de un Entorno Virtual para Identificar la Contaminación Hídrica Asociada a un Botadero de Residuos

Repositorio técnico correspondiente al proyecto de **Realidad Virtual en Unity 6**, desarrollado para representar de manera educativa el impacto de la disposición inadecuada de residuos sólidos (botadero) sobre una fuente hídrica cercana.

* **Universidad:** Universidad Nacional Federico Villarreal (UNFV)
* **Facultad:** Ingeniería Geográfica, Ambiental y Ecoturismo — Escuela Profesional de Ingeniería Ambiental
* **Asignatura:** Tesis I
* **Docente:** Ing. Cuya Matos Oscar Alejandro
* **Año:** 2026

---

## Estructura del Repositorio (`TRABAJO_1`)
* `Scripts/`: Código fuente en C# desarrollado para la navegación móvil y el monitoreo ambiental simulado.
* `Prompts/`: Bitácora detallada de las consultas y soluciones iteradas mediante Inteligencia Artificial (`bitacora_prompts.md`).
* `Documentacion/` *(o archivos PDF en raíz)*: Minutas de avance, bitácora de desarrollo e informe final sistematizado.

---

## Scripts Principales (`/Scripts`)
1. **`MovimientoIngeniero.cs`**: Controla el desplazamiento del usuario en el entorno virtual. Implementa una solución híbrida para dispositivos móviles sin giroscopio (Samsung Galaxy A05s), combinando rotación horizontal mediante pantalla táctil (`Input.touchCount`), inclinación vertical mediante acelerómetro (`Input.acceleration`) y avance automático al inclinar la vista hacia el suelo (`> 15°`).
2. **`SensorAmbiental.cs`**: Gestiona la interfaz de simulación de monitoreo de calidad de agua (`TextMeshProUGUI`). Simula la estabilización de electrodos durante 2 segundos y muestra parámetros comparativos (pH, Oxígeno Disuelto, Conductividad Eléctrica y evaluación frente a los ECA para Agua Categoría 3) en tres estaciones:
   * **E-01:** Sector Lara *(Cumple ECA Categoría 3)*
   * **E-02:** Zona de Impacto - Confluencia El Cebollar *(Alerta por lixiviados)*
   * **E-03:** Sector Socabaya Viejo *(Zona de mezcla)*

---

## Integrantes (Grupo 4)
* Arana Mayanga Chaaron Fiorela
* Bautista Bruno Abigail
* Bueno Salvatierra Medalit Betzabe
* Flores Portilla Allisson Lucia
* Limachi Musaja Ana Maria
* Marcos Arrieta Elian Keyla
* Michue Justo Rosaura Jhoana
