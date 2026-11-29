# Bitácora de Prompts e Interacción con IA (Gemini)
**Proyecto:** Desarrollo de un Entorno Virtual para Identificar la Contaminación Hídrica Asociada a un Botadero de Residuos  
**Curso:** Tesis I — Facultad de Ingeniería Geográfica, Ambiental y Ecoturismo (UNFV)  

---

## 1. Programación de Movimiento VR sin Giroscopio (`MovimientoIngeniero.cs`)
* **Contexto / Problema:** Al compilar el proyecto de Unity 6 con Google Cardboard XR Plugin en el dispositivo de prueba (Samsung Galaxy A05s), el seguimiento de cabeza no respondía porque el teléfono carece de sensor de giroscopio físico.
* **Prompt utilizado:**
  > "Estoy desarrollando un entorno de realidad virtual en Unity 6 para Android, pero el celular de prueba (Samsung Galaxy A05s) no tiene giroscopio. Crea un script en C# llamado `MovimientoIngeniero` usando CharacterController que permita girar horizontalmente deslizando el dedo en la pantalla táctil (`Input.touchCount`), mirar arriba y abajo usando el acelerómetro (`Input.acceleration`), y avanzar automáticamente hacia adelante cuando el usuario incline la cabeza mirando hacia el suelo en un ángulo mayor a 15 grados."
* **Iteración y ajuste técnico:** Se limitó la inclinación vertical con `Mathf.Clamp(rotacionX, -60f, 60f)` para evitar inversión de cámara y se ajustó la velocidad de desplazamiento a `8.0f` y sensibilidad táctil a `0.2f`.

---

## 2. Simulación de Monitoreo de Calidad de Agua (`SensorAmbiental.cs`)
* **Contexto / Problema:** Se necesitaba que el participante compare puntos de muestreo (zona sin alerta vs. zona impactada por lixiviados del botadero) mediante una interfaz educativa con parámetros físicos y químicos simulados.
* **Prompt utilizado:**
  > "Crea un script en C# para Unity llamado `SensorAmbiental` usando TextMeshProUGUI (`Texto_Pantalla`). Debe almacenar variables públicas editables en el Inspector para código de estación, ubicación, pH, oxígeno disuelto, conductividad eléctrica y evaluación ECA. Al activarse, debe mostrar una barra o porcentaje de estabilización de electrodos durante 2 segundos y luego imprimir el reporte comparativo con formato de colores."
* **Iteración y ajuste técnico:** Se configuraron 3 estaciones de monitoreo (`E-01` Sector Lara, `E-02` Confluencia El Cebollar con alerta roja por lixiviados y `E-03` Sector Socabaya Viejo) y se agregó `Mathf.Clamp01` para que el porcentaje de carga llegue exactamente al 100% sin desbordarse.

---

## 3. Anclaje del Sistema de Partículas (`ContaminacionInvisible`)
* **Contexto / Problema:** Al probar la escena en la vista `Game`, el efecto visual de partículas que simula los contaminantes en el agua se desplazaba junto con la cámara del jugador en lugar de quedarse fijo en el cauce.
* **Prompt utilizado:**
  > "En Unity 6 tengo un objeto con Particle System para representar contaminación invisible en un río, pero al mover al personaje parece que las partículas siguen a la cámara. ¿Cómo configuro la jerarquía y el componente Particle System para que el efecto quede anclado a coordenadas fijas del río y solo sea visible al acercarse?"
* **Resultado:** Se desvinculó el objeto de la cámara principal en la jerarquía, se fijaron sus coordenadas `(X, Y, Z)` sobre la superficie del agua y se verificó su comportamiento desde la vista `Game`.

---

## 4. Solución de Errores de Compilación Android y Optimización Móvil
* **Contexto / Problema:** Al exportar el APK para Android surgieron los errores `Gradle MergeNativeDebugMetadataTask` y `"Unable to initialize the Unity Engine"`, además de caída de FPS en el celular.
* **Prompt utilizado:**
  > "Al compilar mi proyecto de Unity 6 a APK para Android me sale el error `MergeNativeDebugMetadataTask` y al abrirlo en un Samsung Galaxy A05s aparece `Unable to initialize the Unity Engine` y va muy lento. ¿Qué ajustes de Player Settings, gráficos y escena debo cambiar para optimizarlo en un teléfono de gama de entrada?"
* **Acciones aplicadas en Unity:**
  * Se movió el proyecto a una ruta corta sin espacios ni caracteres especiales y se liberó almacenamiento en disco.
  * Se cambió `Active Input Handling` a **Both** para compatibilidad con controles táctiles y acelerómetro.
  * Se sustituyó el perfil gráfico de PC por **`Mobile_RPAsset`**.
  * Se configuró compresión de texturas **ASTC**, se desactivaron sombras en la luz direccional (`No Shadows`), se reemplazaron modelos de terreno `High` por versiones ligeras **`Proxy`**, se retiró vegetación densa (`SpeedTree Foliage`) y se limitó la tasa de refresco mediante `Application.targetFrameRate = 30`.
