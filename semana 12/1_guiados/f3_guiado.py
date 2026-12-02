from pathlib import Path

import pandas as pd

DATOS = Path(__file__).parent / "nacimientos_defunciones.csv"
datos = pd.read_csv(DATOS)

# Paso 2: la condición sola (muestra True/False)
print(datos["Año"] >= 2010)

# Paso 3: usar la condición dentro de datos[...] y guardarla
filtro = datos["Año"] >= 2010
desde_2010 = datos[filtro]

# Paso 4: años con más de 80000 nacimientos
filtro = datos["Nacimientos"] > 80000
muchos_nacimientos = datos[filtro]

# Paso 5: mostrar ambas tablas y su cantidad de filas
print(desde_2010, "\nCantidad Registros:", len(desde_2010))
print(muchos_nacimientos, "\nCantidad años:", len(muchos_nacimientos))