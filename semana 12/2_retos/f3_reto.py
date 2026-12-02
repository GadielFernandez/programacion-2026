"""FILTRO 3 · RETO — Su propio año
Cargue el CSV en datos y cree:

  MI_ANIO              su año de nacimiento (número entre 1950 y 2024)
  desde_mi_anio        registros desde MI_ANIO en adelante (incluido)
  muchas_defunciones   registros con más de 25000 defunciones
  registro_MI_ANIO        el registro del año MI_ANIO

Muestre cada tabla y su cantidad de filas.
RESULTADO ESPERADO: muchas_defunciones tiene 5 filas.

CÓMO ENCONTRAR EL CSV (está en la misma carpeta que este archivo)
    from pathlib import Path
    RUTA = Path(__file__).parent / "nacimientos_defunciones.csv"

Compruebe: python verificar.py r3
"""

# Escriba TODO su código debajo de esta línea

from pathlib import Path

import pandas as pd

DATOS = Path(__file__).parent / "nacimientos_defunciones.csv"
datos = pd.read_csv(DATOS)

mi_anio = 1996# Cambie este valor a su año de nacimiento
desde_mi_anio = datos[datos["Año"] >= mi_anio]
muchas_defunciones = datos[datos["Defunciones"] > 25000]
registro_mi_anio = datos[datos["Año"] == mi_anio]

print(f"Registros desde {mi_anio} en adelante:")
print(desde_mi_anio)
print(f"\nCantidad de registros desde {mi_anio}: {len(desde_mi_anio)}")
print(f"\nRegistros con más de 25000 defunciones:")
print(muchas_defunciones)
print(f"\nCantidad de registros con más de 25000 defunciones: {len(muchas_defunciones)}")
print(f"\nRegistro del año {mi_anio}:")
print(registro_mi_anio)
