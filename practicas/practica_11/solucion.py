# Práctica 11: concurrent.futures
# Nombre: 
# Número de cuenta:

from concurrent.futures import (
    ThreadPoolExecutor, 
    ProcessPoolExecutor,
    as_completed,
    TimeoutError
)
import urllib.request
import time
from typing import Callable, Any


# ============== THREADPOOLEXECUTOR PARA I/O ==============

def descargar_url(url: str) -> tuple[str, int]:
    """
    Descarga contenido de una URL.
    
    Args:
        url: URL a descargar
        
    Returns:
        Tupla (url, tamaño_en_bytes)
    """
    # TODO: Implementar
    try:
        with urllib.request.urlopen(url) as response:
            contenido = response.read()
            return (url, len(contenido))
    except Exception as e:

        return (url, 0)


def descargar_paralelo(urls: list[str], max_workers: int = 5) -> list[tuple]:
    """
    Descarga múltiples URLs en paralelo usando ThreadPoolExecutor.
    
    Args:
        urls: Lista de URLs a descargar
        max_workers: Número máximo de threads
        
    Returns:
        Lista de (url, tamaño) para cada URL
    """
    # TODO: Implementar usando ThreadPoolExecutor
    resultados = []
    with ThreadPoolExecutor(max_workers=max_workers) as executor:
       
        for resultado in executor.map(descargar_url, urls):
            resultados.append(resultado)
            
    return resultados


# ============== PROCESSPOOLEXECUTOR PARA CPU ==============

def factorizar(n: int) -> list[int]:
    """
    Encuentra los factores primos de un número.
    
    Args:
        n: Número a factorizar
        
    Returns:
        Lista de factores primos
    """
    # TODO: Implementar
    factores = []
    d = 2
    while d * d <= n:
        while (n % d) == 0:
            factores.append(d)
            n //= d
        d += 1
    if n > 1:
        factores.append(n)
    return factores


def factorizar_paralelo(numeros: list[int], max_workers: int = 4) -> dict:
    """
    Factoriza múltiples números en paralelo.
    
    Args:
        numeros: Lista de números a factorizar
        max_workers: Número máximo de procesos
        
    Returns:
        Diccionario {numero: [factores]}
    """
    # TODO: Implementar usando ProcessPoolExecutor
    resultados = {}
    with ProcessPoolExecutor(max_workers=max_workers) as executor:
        # zip nos ayuda a empatar el número original con su resultado del map
        for numero, factores in zip(numeros, executor.map(factorizar, numeros)):
            resultados[numero] = factores
            
    return resultados


# ============== MANEJO DE FUTUROS ==============

def ejecutar_con_timeout(funcion: Callable, args: tuple, 
                         timeout: float) -> Any:
    """
    Ejecuta una función con límite de tiempo.
    
    Args:
        funcion: Función a ejecutar
        args: Argumentos de la función
        timeout: Tiempo máximo en segundos
        
    Returns:
        Resultado de la función o None si se agota el tiempo
    """
    # TODO: Implementar
    with ThreadPoolExecutor(max_workers=1) as executor:
        futuro = executor.submit(funcion, *args)
        try:
            return futuro.result(timeout=timeout)
        except TimeoutError:
            return None


def ejecutar_batch_con_progreso(tareas: list[tuple[Callable, tuple]], 
                                 max_workers: int = 4) -> list:
    """
    Ejecuta tareas mostrando progreso conforme terminan.
    
    Args:
        tareas: Lista de (funcion, args)
        max_workers: Número máximo de workers
        
    Returns:
        Lista de resultados
    """
    # TODO: Implementar usando as_completed
    resultados = []
    with ThreadPoolExecutor(max_workers=max_workers) as executor:
        # Mandamos todas las tareas al pool
        futuros = [executor.submit(func, *args) for func, args in tareas]
        
        total_tareas = len(tareas)
        # as_completed nos va dando los futuros conforme van terminando (sin importar el orden inicial)
        for i, futuro in enumerate(as_completed(futuros), start=1):
            resultados.append(futuro.result())
            # Imprimimos el progreso en consola
            print(f"Progreso: {i}/{total_tareas} tareas completadas...")
            
    return resultados


if __name__ == "__main__":
    # Ejemplo de descarga paralela
    urls = [
        "https://www.python.org",
        "https://www.google.com",
        "https://www.github.com",
    ]
    
    print("Descargando URLs...")
    inicio = time.time()
    resultados = descargar_paralelo(urls)
    print(f"Tiempo: {time.time() - inicio:.2f}s")
    for url, size in resultados:
        print(f"  {url}: {size} bytes")
