"""
Sistema de análisis de datos de seguridad
Proyecto final - Metodología ágil IteraFlex

Analiza datos de un sistema de seguridad (asistencia de oficiales,
marcas de rondas e incidentes) usando solo Python básico:
listas, diccionarios, ciclos, condicionales y archivos de texto (CSV).

Los datos son SIMULADOS. La primera vez que se ejecuta, el programa los
genera y los guarda en tres archivos CSV:
    asistencia.csv  -> oficial, fecha, entrada, salida
    marcas.csv      -> oficial, fecha, ronda, punto, hora
    incidentes.csv  -> id, oficial, fecha, tipo, gravedad
Las siguientes veces, el programa lee los datos desde esos archivos.

Estructura (cada bloque corresponde a una iteración del proyecto):
    Iteración 1 -> Datos y exploración
    Iteración 2 -> Filtrado de datos
    Iteración 3 -> Procesamiento y métricas
    Iteración 4 -> Presentación de resultados (menú)
"""

import random

# =====================================================================
# ITERACIÓN 1: DATOS Y EXPLORACIÓN
# =====================================================================

# Diccionario: oficial -> probabilidad de marcar cada punto de ronda.
# (Solo se usa para SIMULAR datos; en un proyecto real vendrían de la app.)
OFICIALES = {
    "Ana Pérez": 0.95,
    "Luis Gómez": 0.80,
    "Marta López": 0.60,
}

# Lista de puntos de control que el oficial debe visitar en cada ronda
PUNTOS = ["Portón principal", "Bodega", "Estacionamiento", "Azotea"]

FECHAS = ["2026-11-16", "2026-11-17", "2026-11-18", "2026-11-19", "2026-11-20"]
RONDAS_POR_TURNO = 2
HORA_ENTRADA_OFICIAL = "06:00"
TOLERANCIA_MINUTOS = 10  # después de este margen se cuenta como tardanza

# Nombres de los archivos y sus columnas (la "estructura" de los datos)
ARCHIVO_ASISTENCIA = "asistencia.csv"
ARCHIVO_MARCAS = "marcas.csv"
ARCHIVO_INCIDENTES = "incidentes.csv"

COLUMNAS_ASISTENCIA = ["oficial", "fecha", "entrada", "salida"]
COLUMNAS_MARCAS = ["oficial", "fecha", "ronda", "punto", "hora"]
COLUMNAS_INCIDENTES = ["id", "oficial", "fecha", "tipo", "gravedad"]


def hora_a_minutos(hora):
    """Convierte '06:30' en 390 (minutos desde la medianoche)."""
    partes = hora.split(":")
    return int(partes[0]) * 60 + int(partes[1])


def minutos_a_hora(minutos):
    """Convierte 390 en '06:30'."""
    return f"{minutos // 60:02d}:{minutos % 60:02d}"


def generar_datos():
    """Crea datos de ejemplo. Devuelve tres listas de diccionarios."""
    random.seed(42)  # misma semilla = mismos datos en cada ejecución

    asistencia = []
    marcas = []

    for fecha in FECHAS:
        for oficial, probabilidad in OFICIALES.items():
            # Entrada entre 5:55 y 6:25, salida entre 13:50 y 14:30
            entrada = hora_a_minutos(HORA_ENTRADA_OFICIAL) + random.randint(-5, 25)
            salida = hora_a_minutos("14:00") + random.randint(-10, 30)
            asistencia.append({
                "oficial": oficial,
                "fecha": fecha,
                "entrada": minutos_a_hora(entrada),
                "salida": minutos_a_hora(salida),
            })
            # Generas marcas de rondas(puntos visitados)durante el turno
            for ronda in range(1, RONDAS_POR_TURNO + 1):
                for punto in PUNTOS:
                    if random.random() < probabilidad:
                        hora_marca = entrada + random.randint(10, 60)  # marca entre 10 y 60 min después de la entrada
                        marcas.append({
                            "oficial": oficial,
                            "fecha": fecha,
                            "ronda": ronda,
                            "punto": punto,
                            "hora": minutos_a_hora(hora_marca),
                        })
                        
    #Generar los incidentes
    incidentes = [
        {"id": "1", "oficial": "Ana Pérez", "fecha": "2026-11-16", "tipo": "Persona sospechosa", "gravedad": "Media"},
        {"id": "2", "oficial": "Luis Gómez", "fecha": "2026-11-17", "tipo": "Alarma de incendio", "gravedad": "Alta"},
        {"id": "3", "oficial": "Marta López", "fecha": "2026-11-18", "tipo": "Accidente menor", "gravedad": "Baja"},
        {"id": "4", "oficial": "Ana Pérez", "fecha": "2026-11-19", "tipo": "Robo en progreso", "gravedad": "Alta"},
        {"id": "5", "oficial": "Ana Pérez", "fecha": "2026-11-19", "tipo": "Robo en progreso", "gravedad": "Alta"},
        {"id": "6", "oficial": "Luis Gómez", "fecha": "2026-11-20", "tipo": "Falla de equipo", "gravedad": "Media"},
        
        
    ] 
    
    return asistencia, marcas, incidentes


#--------------------------------------------
#Manejo de archivos CSV
#--------------------------------------------
def guardar_csv(nombre_archivo, columnas, datos):
    """Guarda una lista de diccionarios en un archivo CSV."""
    with open(nombre_archivo, "w", encoding="utf-8") as f:
        # Escribir encabezado
        f.write(",".join(columnas) + "\n")
        # Escribir filas
        for fila in datos:
            valores = [str(fila[col]) for col in columnas]
            f.write(",".join(valores) + "\n")
            
def leer_csv(nombre_archivo):
    """lee un archivo CSV y devuelve una lista de diccionarios."""
    archivo = open(nombre_archivo, "r", encoding="utf-8")
    lineas = archivo.read().slitlines()
    archivo.close()
    
    columnas = lineas[0].split(",")
    registros = []
    for linea in lineas[1:]:
        if linea.strip() == "":
            continue  # saltar líneas vacías
        valores = linea.split(",")
        registro = {}
        for posicion in range(len(columnas)):
            registro[columnas[posicion]] = valores[posicion]
        registros.append(registro)
    return registros
        
def archivo_existe(nombre_archivo):
    """Devuelve True si el archivo se puede abrir para lectura."""
    try:
        archivo = open(nombre_archivo, "r", encoding="utf-8")
        archivo.close()
        return True
    except FileNotFoundError:
        return False   
    
def guardar_datos(asistencia, marcas, incidentes):  
    """guarda los tres conjuntos de datos en sus archivos"""
    guardar_csv(ARCHIVO_ASISTENCIA, asistencia,COLUMNAS_ASISTENCIA)
    guardar_csv(ARCHIVO_MARCAS, marcas, COLUMNAS_MARCAS)
    guardar_csv(ARCHIVO_INCIDENTES, incidentes, COLUMNAS_INCIDENTES)
    
    
def cargar_datos():
    """lee los datos desde los CSV. si los archivos no existen todavía, primero genera los datos simulados y los guarda"""
    if not (archivo_existe(ARCHIVO_ASISTENCIA) and archivo_existe(ARCHIVO_MARCAS) and archivo_existe(ARCHIVO_INCIDENTES)):
            print("No se encontraron los archivos CSV. Generando datos simulados")
            asistencia, marcas, incidentes = generar_datos()
            guardar_datos(asistencia, marcas, incidentes)
            print("Archivos creados: Asistencia.csv, marcas.csv, inidentes.csv")
            
            asistencia = leer_csv(ARCHIVO_ASISTENCIA)
            marcas = leer_csv(ARCHIVO_MARCAS)
            incidentes = leer_csv(ARCHIVO_INCIDENTES)
    # Al leer un archivo CSV todo es texto, por lo que hay que convertir los números a int.
    for marca in marcas:
        marca["ronda"] = int(marca["ronda"])
    for incidente in incidentes:
        incidente["id"] = int(incidente["id"])
    return asistencia, marcas, incidentes

def explorar(asistencia, marcas, incidentes):
    """Devuelve un diccionario con un resumen general de los datos"""
    oficiales = []
    for registro in asistencia:
        if registro["oficial"] not in oficiales:
            oficiales.append(registro["oficial"])
    return {
        "oficiales": oficiales,
        "total_asistencia": len(asistencia),
        "total_marcas": len(marcas),
        "total_incidentes": len(incidentes)
    }
    
#--------------------------------------------
#--------------FILTRADO DE DATOS-------------
#--------------------------------------------

def filtrar_por_oficial(registros, oficial):
    """devuelve solo los registros de un oficial"""
    resultado = []
    for registro in registros:
        if registro["oficial"] == oficial:
            resultado.append(registro)
    return resultado
   
def filtrar_por_fecha(registros, fecha): 
    """Devuelve solo los registros de una fecha"""
    resultado = []
    for registro in registros(registros, fecha):
        if registro["fecha"] == fecha:
            resultado.append(registro)
    return resultado

def filtrar_por_incidentes_graves(incidentes):
    graves = []
    for incidente in incidentes:
        if incidente["gravedad"] == "Alta":
            graves.append(incidente)
    return graves
        

# ====================================== 
# ITERACIÓN 3: PROCESAMIENTO Y MÉTRICAS
# ======================================

def analizar_asistencia(asistencia):
    """Calcula por oficial: turnos, horas trabajadas y tardanzas."""
    resumen = {}
    for registro in asistencia:
        nombre = registro["oficial"]
        if nombre not in resumen:
            resumen[nombre] = {"turnos": 0, "minutos": 0, "tardanzas": 0}

        entrada = hora_a_minutos(registro["entrada"])
        salida = hora_a_minutos(registro["salida"])

        resumen[nombre]["turnos"] += 1
        resumen[nombre]["minutos"] += salida - entrada

        limite = hora_a_minutos(HORA_ENTRADA_OFICIAL) + TOLERANCIA_MINUTOS
        if entrada > limite:
            resumen[nombre]["tardanzas"] += 1
            
        return resumen
    
def clasificar_cumplimiento(porcentaje):
    """convierte un porcentaje en una categoría(condicionales)"""
    if porcentaje >= 90:
        return "Excelente"
    elif porcentaje >= 75:
        return "Aceptable"
    else:
        return "Requiere atención"    
    
def analizar_rondas(asistencia, marcas):
    """
    Compara las marcas esperadas contra las realizadas.
    Devuelve (cumplimiento por oficial, puntos omitidos por punto).
    """
    # Conjunto de marcas realizadas, para buscar rápido si existe una
    realizadas = set()
    for marca in marcas:
        realizadas.add((marca["oficial"], marca["fecha"], marca["ronda"], marca["punto"]))

    cumplimiento = {}
    omitidos = {}
    for punto in PUNTOS:
        omitidos[punto] = 0

    for turno in asistencia:
        nombre = turno["oficial"]
        if nombre not in cumplimiento:
            cumplimiento[nombre] = {"esperadas": 0, "realizadas": 0}

        for ronda in range(1, RONDAS_POR_TURNO + 1):
            for punto in PUNTOS:
                cumplimiento[nombre]["esperadas"] += 1
                if (nombre, turno["fecha"], ronda, punto) in realizadas:
                    cumplimiento[nombre]["realizadas"] += 1
                else:
                    omitidos[punto] += 1
                    

                    

     # Agregar porcentaje y categoría a cada oficial
    for nombre in cumplimiento:
        datos = cumplimiento[nombre]
        datos["porcentaje"] = datos["realizadas"] / datos["esperadas"] * 100
        datos["categoria"] = clasificar_cumplimiento(datos["porcentaje"])

    return cumplimiento, omitidos 

# ====================================
# ITERACIÓN 4: PRESENTACIÓN
# ====================================

def titulo(texto):
    print()
    print("=" * 60)
    print(texto.upper())
    print("=" * 60)  
    
     
    
def mostrar_resumen(asistencia, marcas, incidentes):
    titulo("Resumen general de los datos")
    for nombre, valor in explorar(asistencia, marcas, incidentes).items():
        print(f"  {nombre:<26} {valor}")
        

def mostrar_asistencia(asistencia):
    titulo("asistencia de oficiales")
    resumen = analizar_asistencia(asistencia)
    print(f"  {'Oficial':<14}{'Turnos':>7}{'Horas':>9}{'Tardanzas':>12}")
    print("  " + "-" * 42)
    for nombre, datos in resumen.items():
        horas = datos["minutos"] / 60
        print(f"  {nombre:<14}{datos['turnos']:>7}{horas:>9.1f}{datos['tardanzas']:>12}") 
    

def mostrar_rondas(asistencia, marcas):
    titulo("Cumplimiento de rondas (marcas)")
    cumplimiento, omitidos = analizar_rondas(asistencia, marcas)

    print(f"  {'Oficial':<14}{'Hechas':>8}{'Esperadas':>11}{'%':>8}  Estado")
    print("  " + "-" * 56)
    for nombre, datos in cumplimiento.items():
        print(f"  {nombre:<14}{datos['realizadas']:>8}{datos['esperadas']:>11}"
              f"{datos['porcentaje']:>7.1f}%  {datos['categoria']}")

    print()
    print("  Puntos con más marcas omitidas:")
    for punto, cantidad in omitidos.items():
        print(f"    - {punto:<20} {cantidad} omitidas")

    peor = clave_de_mayor_valor(omitidos)
    print(f"\n  >> Punto más descuidado: {peor}")
    

def mostrar_incidentes(incidentes):
    titulo("Reporte de incidencias")
    print(f"  Total de incidentes: {len(incidentes)}")

    print("\n  Por tipo:")
    por_tipo = contar_por_campo(incidentes, "tipo")
    for tipo, cantidad in por_tipo.items():
        print(f"    - {tipo:<22} {cantidad}")

    print("\n  Por gravedad:")
    por_gravedad = contar_por_campo(incidentes, "gravedad")
    for nivel in ["Alta", "Media", "Baja"]:
        cantidad = por_gravedad.get(nivel, 0)
        print(f"    - {nivel:<22} {cantidad}")

    print("\n  Incidentes de gravedad ALTA:")
    for incidente in filtrar_incidentes_graves(incidentes):
        print(f"    #{incidente['id']} {incidente['fecha']} - "
              f"{incidente['tipo']} ({incidente['oficial']})")

    print(f"\n  >> Tipo más frecuente: {clave_de_mayor_valor(por_tipo)}") 
        
        