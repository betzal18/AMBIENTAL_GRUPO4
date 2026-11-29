import pandas as pd
import matplotlib.pyplot as plt

# 1. Datos de las estaciones evaluadas en el patio UNFV (Diagnóstico microclimático)
estaciones = pd.DataFrame({
    "estacion": ["P1", "P2", "P3", "P4", "P5", "P6", "P7", "P8", "P9", "P10"],
    "zona": [
        "Fachada Administración", "Árbol y banca FIIS 1", "Árbol y banca FIIS 2",
        "Escaleras exteriores", "Bajo voladizo 1", "Pórtico sombreado",
        "Cola entrada comedor", "Pasillo lateral", "Patio central norte", "Patio central sur"
    ],
    "temp_max_c": [33.5, 31.6, 31.9, 30.6, 19.9, 20.0, 30.8, 27.5, 31.2, 31.3],
    "tipo_uso": [
        "Permanencia", "Permanencia", "Permanencia",
        "Transito rapido", "Sombra existente", "Sombra existente",
        "Permanencia", "Transito rapido", "Superficie abierta", "Superficie abierta"
    ]
})

# 2. Aplicación de criterios de priorización (T >= 30 °C y funcionalidad)
def evaluar_prioridad(fila):
    if fila["temp_max_c"] < 30.0:
        return "No prioritaria (T < 30 °C)"
    if fila["tipo_uso"] == "Transito rapido":
        return "Excluida (Zona de paso rápido)"
    return "Alta Prioridad"

estaciones["estado_priorizacion"] = estaciones.apply(evaluar_prioridad, axis=1)

# 3. Asignación de medidas y estimación conservadora de mitigación (°C)
medidas = {
    "P1": ("Pérgola ligera + bancas", 4.0),
    "P2": ("Ampliación arbolado (Molle costeño)", 1.5),
    "P3": ("Ampliación arbolado (Molle costeño)", 1.5),
    "P7": ("Pérgola junto a fachada comedor", 4.0),
    "P9": ("Pavimento reflectante + juntas vegetadas", 5.0),
    "P10": ("Pavimento reflectante + juntas vegetadas", 5.0)
}

estaciones["medida_propuesta"] = estaciones["estacion"].map(
    lambda x: medidas[x][0] if x in medidas else "Sin intervención"
)
estaciones["reduccion_estimada_c"] = estaciones["estacion"].map(
    lambda x: medidas[x][1] if x in medidas else 0.0
)
estaciones["temp_proyectada_c"] = estaciones["temp_max_c"] - estaciones["reduccion_estimada_c"]

# Exportar tabla resumen
estaciones.to_csv("matriz_priorizacion_unfv.csv", index=False, encoding="utf-8-sig")
print(estaciones[["estacion", "zona", "temp_max_c", "estado_priorizacion", "medida_propuesta", "temp_proyectada_c"]])

# 4. Gráfico comparativo: Temperatura actual vs. Proyectada en zonas prioritarias
prioritarias = estaciones[estaciones["estado_priorizacion"] == "Alta Prioridad"]

plt.figure(figsize=(9, 5))
x = range(len(prioritarias))
plt.bar([i - 0.18 for i in x], prioritarias["temp_max_c"], width=0.36, label="T° Superficial Actual (°C)", color="#d95f02")
plt.bar([i + 0.18 for i in x], prioritarias["temp_proyectada_c"], width=0.36, label="T° Proyectada con Mitigación (°C)", color="#1b9e77")
plt.axhline(30, color="red", linestyle="--", linewidth=1, label="Umbral Núcleo Cálido (30 °C)")

plt.xticks(x, prioritarias["estacion"])
plt.ylabel("Temperatura Superficial (°C)")
plt.title("Mitigación Térmica Estimada en Zonas Prioritarias - Patio UNFV")
plt.legend()
plt.tight_layout()
plt.savefig("grafico_mitigacion_termica_unfv.png", dpi=300)
plt.close()
