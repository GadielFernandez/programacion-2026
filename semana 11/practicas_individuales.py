import pandas as pd
import numpy as np

empleados = pd.DataFrame({
    "nombre":       ["Ana", "Luis", "María", "Pedro", "Sofía", "Carlos", "Lucía", "Diego", "Elena", "Jorge"],
    "edad":         [25, 32, 41, 28, 35, 45, 23, 38, 30, 52],
    "ciudad":       ["Guatemala", "Antigua", "Guatemala", "Xela", "Antigua",
                     "Guatemala", "Xela", "Antigua", "Guatemala", "Xela"],
    "departamento": ["Ventas", "TI", "TI", "Ventas", "RRHH",
                     "Finanzas", "Ventas", "TI", "RRHH", "Finanzas"],
    "salario":      [3000, 4500, 5200, np.nan, 4800, 6000, 2800, 5500, np.nan, 6500],
    "antiguedad":   [1, 4, 10, 2, 6, 15, 1, 8, 3, 20],
})

mayores_30 =  empleados[empleados["edad"] > 30]
print("------Ejercicio 1------")
print(mayores_30)

empleados_Antigua = empleados[empleados["ciudad"] == "Antigua"]
print("------Ejercicio 2------")
print(empleados_Antigua)

nombre_y_salario = empleados[["nombre", "salario"]]
print("------Ejercicio 3------")
print(nombre_y_salario)

empleados_TI = empleados[(empleados["departamento"] == "TI") & (empleados["edad"] < 40)]
print("------Ejercicio 4------")
print(empleados_TI)

empleados_Guatemala_Xela = empleados[(empleados["ciudad"] == "Guatemala") | (empleados["ciudad"] == "Xela")]
print("------Ejercicio 5------")
print(empleados_Guatemala_Xela)

antiguedad_mayor_5_salario_mayor_5000 = empleados[(empleados["antiguedad"] >= 5) & (empleados["salario"] > 5000)]
print("------Ejercicio 6------")
print(antiguedad_mayor_5_salario_mayor_5000)

no_Guatemala_menores_30 = empleados[(empleados["ciudad"] != "Guatemala") & (empleados["edad"] < 30)]
print("------Ejercicio 7------")
print(no_Guatemala_menores_30)

empleados_TI_mayor_5000 = empleados[(empleados["departamento"] == "TI") & (empleados["salario"] > 5000)]
print("------Ejercicio 8------")
print(empleados_TI_mayor_5000)

empleados_ventas_rrhh = empleados[(empleados["departamento"] == "Ventas") | (empleados["departamento"] == "RRHH")]
print("------Ejercicio 9------")
print(empleados_ventas_rrhh)

empleados_xela_antiguedad_menor_5 = empleados[(empleados["ciudad"] == "Xela") & (empleados["antiguedad"] < 5)]
print("------Ejercicio 10------")
print(empleados_xela_antiguedad_menor_5)

empleados_entre_30_40 = empleados[empleados["edad"].between(30, 40)]
print("------Ejercicio 11------")
print(empleados_entre_30_40)

empleados_ti_finanzas = empleados[empleados["departamento"].isin(["TI", "Finanzas"])] 
print("------Ejercicio 12------")
print(empleados_ti_finanzas)

no_empleados_Ventas = empleados[~empleados["departamento"].isin(["Ventas"])]
print("------Ejercicio 13------")
print(no_empleados_Ventas)

empleados_no_salario = empleados[empleados["salario"].isna()]
print("------Ejercicio 14------")
print(empleados_no_salario)