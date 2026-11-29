"""
GENERACIÓN DE GRÁFICO DE PARETO Y CONCENTRACIÓN TERRITORIAL (CR3 / CR5)
Reproduce la Figura 4 del informe: Participación individual y acumulada (2023)
"""

from pathlib import Path
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

SALIDA = Path("resultados_bosque_amazonico")
SALIDA.mkdir(exist_ok=True)

# Datos departamentales publicados (ha)
datos = pd.DataFrame({
    "departamento": [
        "Ucayali", "Loreto", "Madre de Dios", "Huánuco", "San Martín",
        "Junín", "Amazonas", "Pasco", "Cusco", "Puno", "Cajamarca",
        "Ayacucho", "La Libertad", "Piura", "Huancavelica"
    ],
    "perdida_2020_ha":,
    "perdida_2023_ha":
})

TOTAL_2020 = 203272
TOTAL_2023 = 132216

# Ordenar por pérdida 2023 de mayor a menor
df = datos.sort_values("perdida_2023_ha", ascending=False).reset_index(drop=True)
df["part_2023"] = (df["perdida_2023_ha"] / TOTAL_2023) * 100
df["acum_2023"] = df["part_2023"].cumsum()

# Cálculo de razones de concentración CR3 y CR5
cr3_2023 = df.head(3)["part_2023"].sum()
cr5_2023 = df.head(5)["part_2023"].sum()
cr5_2020 = (datos.sort_values("perdida_2020_ha", ascending=False).head(5)["perdida_2020_ha"].sum() / TOTAL_2020) * 100

# Construcción de figura doble (Figura 4 del informe)
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(13, 5.5), gridspec_kw={"width_ratios": [1.6, 1]})

# Panel izquierdo: Pareto 2023
x = np.arange(len(df))
ax1.bar(x, df["part_2023"], color="#2b5c6b", label="Participación 2023 (%)")
ax1.set_xticks(x)
ax1.set_xticklabels(df["departamento"], rotation=65, ha="right", fontsize=8.5)
ax1.set_ylabel("Participación individual (%)")
ax1.set_ylim(0, 25)

ax1_acum = ax1.twinx()
ax1_acum.plot(x, df["acum_2023"], color="#d98a2b", marker="o", linewidth=2, label="Acumulado (%)")
ax1_acum.set_ylabel("Acumulado (%)")
ax1_acum.set_ylim(0, 105)
ax1.set_title("Participación individual y acumulada (2023)")

# Panel derecho: Comparación CR3 / CR5
etiquetas = ["CR3 2023", "CR5 2023", "CR5 2020"]
valores = [cr3_2023, cr5_2023, cr5_2020]
colores = ["#a8c6cf", "#2b5c6b", "#c98a3e"]

y_pos = np.arange(len(etiquetas))
barras = ax2.barh(y_pos, valores, color=colores, height=0.55)
ax2.set_yticks(y_pos)
ax2.set_yticklabels(etiquetas)
ax2.invert_yaxis()
ax2.set_xlim(0, 100)
ax2.set_xlabel("Participación conjunta (%)")
ax2.set_title("Indicadores de concentración territorial")

for barra, val in zip(barras, valores):
    ax2.text(val + 1.5, barra.get_y() + barra.get_height() / 2, f"{val:.2f}%", va="center", fontsize=9)

plt.tight_layout()
plt.savefig(SALIDA / "Figura_4_pareto_concentracion_CR3_CR5.png", dpi=300)
plt.close()

print(f"Gráfico generado: CR3 2023 = {cr3_2023:.2f}% | CR5 2023 = {cr5_2023:.2f}% | CR5 2020 = {cr5_2020:.2f}%")
