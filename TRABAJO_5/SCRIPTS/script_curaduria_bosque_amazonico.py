"""
SCRIPT DE CURADURÍA Y ANÁLISIS DE PÉRDIDA DE BOSQUE HÚMEDO AMAZÓNICO DEL PERÚ
Periodo nacional: 2001-2023 | Cortes departamentales: 2020 y 2023
El script conserva los valores publicados y documenta las comprobaciones.
No estima emisiones, reservas ni secuestro de carbono.
"""

from pathlib import Path
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

SALIDA = Path("resultados_bosque_amazonico")
SALIDA.mkdir(exist_ok=True)

# 1. Serie nacional publicada (ha): 2001-2023
serie = pd.DataFrame({
    "anio": list(range(2001, 2024)),
    "perdida_ha": [
        83995, 79830, 72872, 93144, 147621, 74499, 106185, 105702,
        152158, 136201, 123562, 149470, 150279, 177566, 156462,
        164662, 155914, 154766, 148426, 203272, 137976, 146575, 132216
    ]
})

# 2. Cortes departamentales publicados (ha)
departamentos = pd.DataFrame({
    "departamento": [
        "Ucayali", "Loreto", "Madre de Dios", "Huánuco", "San Martín",
        "Junín", "Amazonas", "Pasco", "Cusco", "Puno", "Cajamarca",
        "Ayacucho", "La Libertad", "Piura", "Huancavelica"
    ],
    "perdida_2020_ha": [
        47267, 34778, 23042, 17911, 20149, 20766, 11541, 8677,
        8858, 5601, 1603, 2711, 128, 68, 171
    ],
    "perdida_2023_ha": [
        29129, 22252, 18779, 17225, 16824, 11828, 5003, 4560,
        3464, 1701, 829, 456, 79, 50, 37
    ]
})

TOTALES_NACIONALES = {2020: 203272, 2023: 132216}

# 3. Curaduría: claves, dominios, continuidad y reconciliación
controles = []
controles.append(["Registros nacionales", len(serie), "Se esperan 23 años"])
controles.append(["Años duplicados", int(serie.anio.duplicated().sum()), "Se espera 0"])
controles.append(["Años faltantes", len(set(range(2001, 2024)) - set(serie.anio)), "Se espera 0"])
controles.append(["Valores nacionales nulos", int(serie.isna().sum().sum()), "Se espera 0"])
controles.append(["Departamentos", len(departamentos), "Se esperan 15 departamentos"])
controles.append(["Departamentos duplicados", int(departamentos.departamento.duplicated().sum()), "Se espera 0"])
controles.append([
    "Suma departamental 2020 (ha)", int(departamentos.perdida_2020_ha.sum()),
    "El total nacional publicado es 203272 ha; conservar discrepancia de -1 ha"
])
controles.append([
    "Diferencia departamental-nacional 2020 (ha)",
    int(departamentos.perdida_2020_ha.sum() - TOTALES_NACIONALES[2020]),
    "No ajustar ni imputar"
])
controles.append([
    "Suma departamental 2023 (ha)", int(departamentos.perdida_2023_ha.sum()),
    "Comparar con total nacional publicado de 132216 ha"
])

pd.DataFrame(controles, columns=["control", "resultado", "criterio"]).to_csv(
    SALIDA / "01_control_curaduria.csv", index=False, encoding="utf-8-sig"
)

# 4. Cambios interanuales y descriptivos
serie["cambio_ha"] = serie.perdida_ha.diff()
serie["variacion_pct"] = serie.perdida_ha.pct_change() * 100
serie["perdida_acumulada_ha"] = serie.perdida_ha.cumsum()
serie.to_csv(SALIDA / "02_serie_nacional_analizada.csv", index=False, encoding="utf-8-sig")

val = serie.perdida_ha
media = val.mean()
desv_pop = val.std(ddof=0)
pendiente, intercepto = np.polyfit(serie.anio - 2012, val, 1)
ajuste = pendiente * (serie.anio - 2012) + intercepto
r2 = 1 - ((val - ajuste) ** 2).sum() / ((val - media) ** 2).sum()

sin_2020 = serie[serie.anio != 2020]
pendiente_sin_2020 = np.polyfit(sin_2020.anio - 2012, sin_2020.perdida_ha, 1)[0]

resumen = pd.DataFrame([
    ["Años", len(val)],
    ["Pérdida acumulada (ha)", val.sum()],
    ["Media (ha/año)", media],
    ["Mediana (ha)", val.median()],
    ["Desviación estándar poblacional (ha)", desv_pop],
    ["Coeficiente de variación (%)", desv_pop / media * 100],
    ["Desviación estándar muestral (ha)", val.std(ddof=1)],
    ["Primer cuartil Q1 (ha)", val.quantile(0.25, interpolation="linear")],
    ["Tercer cuartil Q3 (ha)", val.quantile(0.75, interpolation="linear")],
    ["Mínimo (ha)", val.min()],
    ["Año mínimo", int(serie.loc[val.idxmin(), "anio"])],
    ["Máximo (ha)", val.max()],
    ["Año máximo", int(serie.loc[val.idxmax(), "anio"])],
    ["Cambio 2023/2022 (ha)", int(val.iloc[-1] - val.iloc[-2])],
    ["Cambio 2023/2022 (%)", (val.iloc[-1] / val.iloc[-2] - 1) * 100],
    ["Cambio 2023/2020 (ha)", int(val.iloc[-1] - val.iloc[19])],
    ["Cambio 2023/2020 (%)", (val.iloc[-1] / val.iloc[19] - 1) * 100],
    ["Pendiente OLS descriptiva (ha/año)", pendiente],
    ["R cuadrado", r2],
    ["Pendiente sin 2020 (ha/año)", pendiente_sin_2020]
], columns=["indicador", "resultado"])

resumen.to_csv(SALIDA / "03_resumen_y_tendencia.csv", index=False, encoding="utf-8-sig")

# 5. Comparación departamental y participaciones
departamentos["cambio_ha"] = departamentos.perdida_2023_ha - departamentos.perdida_2020_ha
departamentos["cambio_pct"] = (departamentos.cambio_ha / departamentos.perdida_2020_ha) * 100
departamentos["participacion_2020_pct"] = (departamentos.perdida_2020_ha / TOTALES_NACIONALES[2020]) * 100
departamentos["participacion_2023_pct"] = (departamentos.perdida_2023_ha / TOTALES_NACIONALES[2023]) * 100

departamentos.sort_values("perdida_2023_ha", ascending=False).to_csv(
    SALIDA / "04_comparacion_departamental.csv", index=False, encoding="utf-8-sig"
)

# 6. Concentración CR3 y CR5: selección independiente en cada año
filas_cr = []
for anio, columna in [(2020, "perdida_2020_ha"), (2023, "perdida_2023_ha")]:
    orden = departamentos.sort_values(columna, ascending=False)
    for k in:
        top = orden.head(k)
        suma = int(top[columna].sum())
        filas_cr.append({
            "anio": anio,
            "indicador": f"CR{k}",
            "suma_top_ha": suma,
            "total_nacional_ha": TOTALES_NACIONALES[anio],
            "participacion_pct": suma / TOTALES_NACIONALES[anio] * 100,
            "departamentos": ", ".join(top.departamento.tolist())
        })

concentracion = pd.DataFrame(filas_cr)
concentracion.to_csv(SALIDA / "05_concentracion_CR3_CR5.csv", index=False, encoding="utf-8-sig")

# 7. Figuras descriptivas
plt.figure(figsize=(10, 5.5))
plt.plot(serie.anio, serie.perdida_ha, marker="o", label="Pérdida anual")
plt.plot(serie.anio, serie.perdida_ha.rolling(3).mean(), label="Media móvil (3 años)")
plt.axvline(2017, linestyle="--", linewidth=1, label="Cambio metodológico documentado")
plt.title("Pérdida publicada de bosque húmedo amazónico (2001-2023)")
plt.xlabel("Año")
plt.ylabel("Pérdida (ha)")
plt.grid(alpha=.25)
plt.legend()
plt.tight_layout()
plt.savefig(SALIDA / "Figura_1_serie_y_media_movil.png", dpi=300)
plt.close()

plt.figure(figsize=(10, 5))
cambios = serie.dropna(subset=["variacion_pct"])
plt.bar(cambios.anio, cambios.variacion_pct)
plt.axhline(0, linewidth=.8)
plt.title("Cambio porcentual interanual de la pérdida")
plt.xlabel("Año")
plt.ylabel("Variación (%)")
plt.tight_layout()
plt.savefig(SALIDA / "Figura_2_variacion_interanual.png", dpi=300)
plt.close()

orden = departamentos.sort_values("perdida_2023_ha")
y = np.arange(len(orden))
plt.figure(figsize=(9, 7))
plt.barh(y - .18, orden.perdida_2020_ha, height=.36, label="2020")
plt.barh(y + .18, orden.perdida_2023_ha, height=.36, label="2023")
plt.yticks(y, orden.departamento)
plt.title("Pérdida departamental: 2020 y 2023")
plt.xlabel("Pérdida (ha)")
plt.legend()
plt.tight_layout()
plt.savefig(SALIDA / "Figura_3_comparacion_departamental.png", dpi=300)
plt.close()

# 8. Exportación consolidada
with pd.ExcelWriter(SALIDA / "Resultados_curaduria_bosque.xlsx", engine="openpyxl") as writer:
    serie.to_excel(writer, sheet_name="Serie nacional", index=False)
    departamentos.to_excel(writer, sheet_name="Departamentos", index=False)
    pd.DataFrame(controles, columns=["control", "resultado", "criterio"]).to_excel(
        writer, sheet_name="Curaduria", index=False
    )
    resumen.to_excel(writer, sheet_name="Descriptivos y OLS", index=False)
    concentracion.to_excel(writer, sheet_name="CR3 CR5", index=False)

print("Proceso finalizado. Resultados guardados en:", SALIDA.resolve())
print("Nota: el análisis corresponde a superficies de pérdida; no calcula carbono.")
