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
    pass


def contar_palabras(archivo: str) -> int:
    """
    Cuenta el número de palabras en un archivo de texto.
    
    Args:
        archivo: Ruta al archivo
        
    Returns:
        Número de palabras
    """
    # TODO: Implementar
    pass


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
    pass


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
    pass


def escribir_csv(archivo: str, datos: list[dict]) -> None:
    """
    Escribe una lista de diccionarios a un archivo CSV.
    
    Args:
        archivo: Ruta al archivo CSV de salida
        datos: Lista de diccionarios a escribir
    """
    # TODO: Implementar
    pass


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
    pass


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
    pass


def escribir_json(archivo: str, datos: Any) -> None:
    """
    Escribe datos a un archivo JSON formateado.
    
    Args:
        archivo: Ruta al archivo JSON de salida
        datos: Datos a escribir (dict, list, etc.)
    """
    # TODO: Implementar
    pass


def merge_json(archivos: list[str], salida: str) -> None:
    """
    Combina múltiples archivos JSON en uno solo.
    Asume que cada archivo contiene un diccionario.
    
    Args:
        archivos: Lista de rutas a archivos JSON
        salida: Ruta al archivo JSON de salida
    """
    # TODO: Implementar
    pass
