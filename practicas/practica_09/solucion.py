# Práctica 9: Ordenamiento Externo
# Nombre: 
# Número de cuenta:

import os
import heapq
import tempfile
from typing import Iterator


def dividir_archivo(archivo: str, chunk_size: int, 
                    directorio_temp: str) -> list[str]:
    """
    Divide un archivo en chunks, ordena cada uno y los guarda.
    
    Args:
        archivo: Ruta al archivo a dividir (un número por línea)
        chunk_size: Cantidad de números por chunk
        directorio_temp: Directorio para archivos temporales
        
    Returns:
        Lista de rutas a los archivos temporales ordenados
    """
    # TODO: Implementar
    pass


def merge_archivos(archivos: list[str], salida: str) -> None:
    """
    Fusiona múltiples archivos ordenados en uno solo.
    Usa heapq.merge para eficiencia.
    
    Args:
        archivos: Lista de rutas a archivos ordenados
        salida: Ruta al archivo de salida
    """
    # TODO: Implementar
    pass


def external_merge_sort(archivo: str, salida: str, 
                        memoria_mb: int = 100) -> None:
    """
    Ordena un archivo grande usando merge sort externo.
    
    Args:
        archivo: Ruta al archivo a ordenar (un número por línea)
        salida: Ruta al archivo de salida ordenado
        memoria_mb: Memoria disponible en MB (aproximada)
    """
    # TODO: Implementar
    # Hint: Estimar chunk_size basado en memoria_mb
    # Un int en Python usa ~28 bytes, más overhead
    pass


def generar_archivo_prueba(archivo: str, n: int) -> None:
    """
    Genera un archivo de prueba con n números aleatorios.
    Útil para probar tu implementación.
    
    Args:
        archivo: Ruta al archivo a crear
        n: Cantidad de números a generar
    """
    import random
    with open(archivo, 'w') as f:
        for _ in range(n):
            f.write(f"{random.randint(0, 1_000_000)}\n")


def verificar_ordenado(archivo: str) -> bool:
    """
    Verifica que un archivo esté ordenado.
    
    Args:
        archivo: Ruta al archivo a verificar
        
    Returns:
        True si está ordenado, False si no
    """
    with open(archivo, 'r') as f:
        prev = float('-inf')
        for linea in f:
            num = int(linea.strip())
            if num < prev:
                return False
            prev = num
    return True
