# Práctica 8: Manejo de Archivos en Python
# Nombre: 
# Número de cuenta:

import csv
import json
from typing import Any


# ============== ARCHIVOS DE TEXTO ==============

def contar_lineas(archivo: str) -> int:
    """
    Cuenta el número de líneas en un archivo de texto.
    
    Args:
        archivo: Ruta al archivo
        
    Returns:
        Número de líneas
    """
    # TODO: Implementar
    #Abrimos el archivo para leerlo y en formato utf-8
    contador = 0
    with open(archivo, 'r', encoding='utf-8') as f:
        #recorremos el archivo linea por linea y en cada iteracion aumentamos el contador en 1
        for linea in f:
            contador += 1
       
        return contador


def contar_palabras(archivo: str) -> int:
    """
    Cuenta el número de palabras en un archivo de texto.
    
    Args:
        archivo: Ruta al archivo
        
    Returns:
        Número de palabras
    """
    # TODO: Implementar
    contador_palabras = -1
    with open(archivo, 'r', encoding='utf-8') as f:
        for linea in f:
            #separamos la linea en palabras con el metodo split y aumentamos el contado por cada palabra
            palabras = linea.split()    
            contador_palabras += len(palabras)
    return contador_palabras


def buscar_en_archivo(archivo: str, patron: str) -> list[int]:
    """
    Busca un patrón y retorna los números de línea donde aparece.
    
    Args:
        archivo: Ruta al archivo
        patron: Texto a buscar
        
    Returns:
        Lista de números de línea (1-indexed)
    """
    # TODO: Implementar
    lineas_encontradas = []
    with open(archivo, 'r', encoding='utf-8') as f:
        for i, linea in enumerate(f, start=1):
            if patron in linea:
                lineas_encontradas.append(i)  
    return lineas_encontradas

# 
# ============== ARCHIVOS CSV ==============

def leer_csv(archivo: str) -> list[dict]:
    """
    Lee un archivo CSV y retorna lista de diccionarios.
    La primera fila se usa como encabezados.
    
    Args:
        archivo: Ruta al archivo CSV
        
    Returns:
        Lista de diccionarios con los datos
    """
    # TODO: Implementar
    resultados = [] 
    with open(archivo, 'r', encoding='utf-8') as f:
        lector = csv.DictReader(f)
        for fila in lector:
            resultados.append(fila)
        return resultados


def escribir_csv(archivo: str, datos: list[dict]) -> None:
    """
    Escribe una lista de diccionarios a un archivo CSV.
    
    Args:
        archivo: Ruta al archivo CSV de salida
        datos: Lista de diccionarios a escribir
    """
    # TODO: Implementar
    if not datos:
        return  # No hay datos para escribir
    with open(archivo, 'w', encoding='utf-8', newline='') as f:
        campos = datos[0].keys()  # Usamos las claves del primer diccionario como encabezados
        escritor = csv.DictWriter(f, fieldnames=campos)
        escritor.writeheader()  # Escribimos los encabezados
        escritor.writerows(datos)  # Escribimos las filas


def filtrar_csv(archivo_entrada: str, archivo_salida: str, 
                columna: str, valor: str) -> int:
    """
    Filtra filas de un CSV donde columna == valor.
    
    Args:
        archivo_entrada: Ruta al CSV de entrada
        archivo_salida: Ruta al CSV de salida
        columna: Nombre de la columna a filtrar
        valor: Valor a buscar
        
    Returns:
        Número de filas que cumplen el criterio
    """
    # TODO: Implementar
    contador = 0
    with open(archivo_entrada, 'r', encoding='utf-8') as f_entrada:
        with open(archivo_salida, 'w', encoding='utf-8', newline='') as f_salida:
            lector = csv.DictReader(f_entrada)
            campos = lector.fieldnames
            escritor = csv.DictWriter(f_salida, fieldnames=campos)
            escritor.writeheader()
            for fila in lector:
                if fila.get(columna) == valor:
                    escritor.writerow(fila)
                    contador += 1
    return contador

# ============== ARCHIVOS JSON ==============

def leer_json(archivo: str) -> dict:
    """
    Lee un archivo JSON y retorna su contenido.
    
    Args:
        archivo: Ruta al archivo JSON
        
    Returns:
        Diccionario con el contenido del JSON
    """
    # TODO: Implementar
    with open(archivo, 'r', encoding='utf-8') as f:
        datos = json.load(f)
    return datos


def escribir_json(archivo: str, datos: Any) -> None:
    """
    Escribe datos a un archivo JSON formateado.
    
    Args:
        archivo: Ruta al archivo JSON de salida
        datos: Datos a escribir (dict, list, etc.)
    """
    # TODO: Implementar
    with open(archivo, 'w', encoding='utf-8') as f:
        json.dump(datos, f, indent=4, ensure_ascii=False)  # Escribimos con indentación para mejor legibilidad


def merge_json(archivos: list[str], salida: str) -> None:
    """
    Combina múltiples archivos JSON en uno solo.
    Asume que cada archivo contiene un diccionario.
    
    Args:
        archivos: Lista de rutas a archivos JSON
        salida: Ruta al archivo JSON de salida
    """
    # TODO: Implementar
    merged_data = {}
    for archivo in archivos:
        with open(archivo, 'r', encoding='utf-8') as f_entrada:
            data = json.load(f_entrada)
            merged_data.update(data)
    with open(salida, 'w', encoding='utf-8') as f_salida:
        json.dump(merged_data, f_salida, indent=4, ensure_ascii=False)