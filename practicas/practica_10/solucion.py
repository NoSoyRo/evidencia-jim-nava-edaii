# Práctica 10: multiprocessing.Pool
# Nombre: 
# Número de cuenta:

from multiprocessing import Pool
import time
from typing import Callable
import math

def es_primo(n: int) -> bool:
    """
    Verifica si un número es primo.
    
    Args:
        n: Número a verificar
        
    Returns:
        True si es primo, False si no
    """
    # TODO: Implementar
    if n <= 1:
        return False
    if n <= 3:
        return True
    if n % 2 == 0 or n % 3 == 0:
        return False
    i = 5
    while i * i <= n:
        if n % i == 0 or n % (i + 2) == 0:
            return False
        i += 6
    return True


def encontrar_primos_secuencial(limite: int) -> list[int]:
    """
    Encuentra todos los primos hasta limite de forma secuencial.
    
    Args:
        limite: Límite superior (inclusive)
        
    Returns:
        Lista de números primos
    """
    # TODO: Implementar
    return [n for n in range(2, limite + 1) if es_primo(n)]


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
    rango_numeros = range(2, limite + 1)

    with Pool(processes=num_procesos) as pool:
        resultados_booleanos = pool.map(es_primo, rango_numeros)
        primos = [num for num, es in zip(rango_numeros, resultados_booleanos) if es]
    return primos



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
    rango_nums = range(inicio, fin + 1)
    
    if funcion == 'suma':
        resultado = sum(rango_nums)
        
    elif funcion == 'producto':
        resultado = math.prod(rango_nums)
        
    elif funcion == 'suma_cuadrados':
        resultado = sum(x**2 for x in rango_nums)
        
    else:
        raise ValueError(f"Operación '{funcion}' no soportada.")
    return float(resultado)


def calcular_paralelo(n: int, funcion: str, num_procesos: int = 4) -> float:
    """
    Divide el rango [1, n] entre procesos y combina resulta*dos.
    
    Args:
        n: Límite superior
        funcion: Función a aplicar
        num_procesos: Número de procesos
        
    Returns:
        Resultado combinado
    """
    # TODO: Implementar usando Pool.starmap
    tamano_chunk = n // num_procesos
    argumentos_starmap = []
    
    inicio_actual = 1
    for i in range(num_procesos):
        fin_actual = inicio_actual + tamano_chunk - 1
        
        if i == num_procesos - 1:
            fin_actual = n
            
        if inicio_actual <= fin_actual:
            argumentos_starmap.append((inicio_actual, fin_actual, funcion))
            
        inicio_actual = fin_actual + 1

    with Pool(processes=num_procesos) as pool:
        resultados_parciales = pool.starmap(procesar_rango, argumentos_starmap)

    if funcion in ('suma', 'suma_cuadrados'):
        resultado_final = sum(resultados_parciales)
    elif funcion == 'producto':
        resultado_final = math.prod(resultados_parciales)
    else:
        raise ValueError(f"Operación '{funcion}' no soportada para combinación.")
        
    return float(resultado_final)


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
    inicio_sec = time.perf_counter()
    _ = encontrar_primos_secuencial(n) 
    fin_sec = time.perf_counter()
    tiempo_secuencial = fin_sec - inicio_sec
    

    inicio_par = time.perf_counter()
    _ = encontrar_primos_paralelo(n, num_procesos=4)
    fin_par = time.perf_counter()
    tiempo_paralelo = fin_par - inicio_par
    if tiempo_paralelo > 0:
        speedup = tiempo_secuencial / tiempo_paralelo
    else:
        speedup = 0.0
    
    num_primos = len([p for p in range(2, n) if es_primo(p)])  # or however you calculate it
    
    return {
        'n': n,
        'num_primos': num_primos,  # ADD THIS LINE
        'tiempo_secuencial': tiempo_secuencial,
        'tiempo_paralelo': tiempo_paralelo,
        'speedup': speedup
    }



  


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
