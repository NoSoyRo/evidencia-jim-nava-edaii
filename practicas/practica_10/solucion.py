# Práctica 10: multiprocessing.Pool
# Nombre: 
# Número de cuenta:

from multiprocessing import Pool
import time
from typing import Callable


def es_primo(n: int) -> bool:
    """
    Verifica si un número es primo.
    
    Args:
        n: Número a verificar
        
    Returns:
        True si es primo, False si no
    """
    # TODO: Implementar
    pass


def encontrar_primos_secuencial(limite: int) -> list[int]:
    """
    Encuentra todos los primos hasta limite de forma secuencial.
    
    Args:
        limite: Límite superior (inclusive)
        
    Returns:
        Lista de números primos
    """
    # TODO: Implementar
    pass


def encontrar_primos_paralelo(limite: int, num_procesos: int = 4) -> list[int]:
    """
    Encuentra todos los primos hasta limite usando Pool.map.
    
    Args:
        limite: Límite superior (inclusive)
        num_procesos: Número de procesos a usar
        
    Returns:
        Lista de números primos
    """
    # TODO: Implementar usando Pool.map
    pass


def procesar_rango(inicio: int, fin: int, funcion: str) -> float:
    """
    Aplica una función a un rango de números.
    
    Args:
        inicio: Inicio del rango
        fin: Fin del rango (inclusive)
        funcion: 'suma', 'producto' o 'suma_cuadrados'
        
    Returns:
        Resultado de la operación
    """
    # TODO: Implementar
    pass


def calcular_paralelo(n: int, funcion: str, num_procesos: int = 4) -> float:
    """
    Divide el rango [1, n] entre procesos y combina resultados.
    
    Args:
        n: Límite superior
        funcion: Función a aplicar
        num_procesos: Número de procesos
        
    Returns:
        Resultado combinado
    """
    # TODO: Implementar usando Pool.starmap
    pass


def comparar_rendimiento(n: int) -> dict:
    """
    Compara tiempo de ejecución secuencial vs paralelo
    para encontrar primos hasta n.
    
    Args:
        n: Límite para búsqueda de primos
        
    Returns:
        Diccionario con tiempos y speedups
    """
    # TODO: Implementar
    pass


if __name__ == "__main__":
    # Ejemplo de uso
    print("Buscando primos hasta 100000...")
    
    inicio = time.time()
    primos_sec = encontrar_primos_secuencial(100000)
    tiempo_sec = time.time() - inicio
    print(f"Secuencial: {len(primos_sec)} primos en {tiempo_sec:.3f}s")
    
    inicio = time.time()
    primos_par = encontrar_primos_paralelo(100000, 4)
    tiempo_par = time.time() - inicio
    print(f"Paralelo (4 proc): {len(primos_par)} primos en {tiempo_par:.3f}s")
    
    print(f"Speedup: {tiempo_sec/tiempo_par:.2f}x")
