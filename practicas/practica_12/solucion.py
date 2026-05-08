# Práctica 12: Patrón Map-Reduce
# Nombre: 
# Número de cuenta:

from multiprocessing import Pool
from collections import defaultdict
from typing import Callable
import re


# ============== MAP-REDUCE BÁSICO ==============

def map_function(documento: str) -> list[tuple[str, int]]:
    """
    Fase Map para contar palabras.
    
    Args:
        documento: Texto a procesar
        
    Returns:
        Lista de tuplas (palabra, 1)
    """
    # TODO: Implementar
    pass


def reduce_function(pares: list[tuple[str, int]]) -> dict[str, int]:
    """
    Fase Reduce: agrupa por clave y suma valores.
    
    Args:
        pares: Lista de (palabra, conteo)
        
    Returns:
        Diccionario {palabra: conteo_total}
    """
    # TODO: Implementar
    pass


def map_reduce(documentos: list[str], num_workers: int = 4) -> dict[str, int]:
    """
    Implementación completa de Map-Reduce para contar palabras.
    
    Args:
        documentos: Lista de documentos (strings)
        num_workers: Número de procesos paralelos
        
    Returns:
        Diccionario {palabra: conteo_total}
    """
    # TODO: Implementar
    pass


# ============== ANÁLISIS DE LOGS ==============

def map_logs(linea: str) -> tuple[str, dict]:
    """
    Parsea una línea de log Apache.
    Formato: IP - - [fecha] "método url" código bytes
    
    Args:
        linea: Línea del archivo de log
        
    Returns:
        Tupla (ip, {requests: 1, bytes: n})
    """
    # TODO: Implementar
    pass


def reduce_logs(datos: list[tuple[str, dict]]) -> dict[str, dict]:
    """
    Agrupa estadísticas por IP.
    
    Args:
        datos: Lista de (ip, stats)
        
    Returns:
        {ip: {total_requests, total_bytes}}
    """
    # TODO: Implementar
    pass


def analizar_logs(archivo_log: str, num_workers: int = 4) -> dict:
    """
    Analiza un archivo de logs usando Map-Reduce.
    
    Args:
        archivo_log: Ruta al archivo de logs
        num_workers: Número de procesos
        
    Returns:
        Estadísticas por IP
    """
    # TODO: Implementar
    pass


# ============== ÍNDICE INVERTIDO ==============

def crear_indice_invertido(documentos: dict[str, str], 
                           num_workers: int = 4) -> dict[str, list[str]]:
    """
    Crea un índice invertido usando Map-Reduce.
    
    Args:
        documentos: {nombre_doc: contenido}
        num_workers: Número de procesos
        
    Returns:
        {palabra: [docs donde aparece]}
    """
    # TODO: Implementar
    pass


def buscar_en_indice(indice: dict[str, list[str]], query: str) -> list[str]:
    """
    Busca documentos que contengan todas las palabras del query.
    
    Args:
        indice: Índice invertido
        query: Palabras a buscar separadas por espacios
        
    Returns:
        Lista de documentos que contienen todas las palabras
    """
    # TODO: Implementar
    pass


if __name__ == "__main__":
    # Ejemplo de conteo de palabras
    documentos = [
        "el gato negro y el perro blanco",
        "el perro juega con el gato",
        "el gato duerme todo el dia"
    ]
    
    resultado = map_reduce(documentos)
    print("Conteo de palabras:")
    for palabra, conteo in sorted(resultado.items(), key=lambda x: -x[1]):
        print(f"  {palabra}: {conteo}")
