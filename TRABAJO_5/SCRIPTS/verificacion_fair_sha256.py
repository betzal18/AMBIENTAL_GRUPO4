"""
CONTROL DE INTEGRIDAD SHA-256 Y METADATOS FAIR
Proyecto: Pérdida de Bosque Húmedo Amazónico del Perú (2001-2023)
"""

import hashlib
import json
from pathlib import Path
from datetime import datetime

CARPETA_RESULTADOS = Path("resultados_bosque_amazonico")

def calcular_sha256(ruta_archivo: Path) -> str:
    sha256 = hashlib.sha256()
    with open(ruta_archivo, "rb") as f:
        for bloque in iter(lambda: f.read(4096), b""):
            sha256.update(bloque)
    return sha256.hexdigest()

def generar_manifiesto_fair():
    if not CARPETA_RESULTADOS.exists():
        print("Ejecuta primero script_curaduria_bosque_amazonico.py para generar los archivos.")
        return

    archivos_auditados = []
    for archivo in sorted(CARPETA_RESULTADOS.glob("*")):
        if archivo.is_file() and archivo.name != "manifiesto_integridad_fair.json":
            archivos_auditados.append({
                "archivo": archivo.name,
                "formato": archivo.suffix.replace(".", "").upper(),
                "tamano_bytes": archivo.stat().st_size,
                "sha256": calcular_sha256(archivo)
            })

    manifiesto = {
        "titulo": "Pérdida de Bosque Húmedo Amazónico del Perú (2001-2023)",
        "fuente_primaria": "Geobosques (MINAM-PNCBMCC / SERFOR)",
        "fecha_verificacion": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "principios_fair": {
            "findable": "Identificadores de archivo estructurados y metadatos de origen",
            "accessible": "Formatos abiertos CSV, PNG y JSON",
            "interoperable": "Codificación UTF-8-SIG y unidades estandarizadas (ha, %)",
            "reusable": "Reglas de curaduría T1-T7 documentadas sin imputación"
        },
        "integridad_archivos": archivos_auditados
    }

    ruta_salida = CARPETA_RESULTADOS / "manifiesto_integridad_fair.json"
    with open(ruta_salida, "w", encoding="utf-8") as f:
        json.dump(manifiesto, f, indent=4, ensure_ascii=False)

    print(f"Manifiesto FAIR y hashes SHA-256 generados en: {ruta_salida}")

if __name__ == "__main__":
    generar_manifiesto_fair()
