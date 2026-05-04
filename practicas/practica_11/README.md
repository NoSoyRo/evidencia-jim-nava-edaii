# Práctica 11: concurrent.futures

## Objetivos
- Usar ThreadPoolExecutor y ProcessPoolExecutor
- Entender diferencias entre threads y procesos
- Manejar futuros y callbacks

## Fecha límite
**Semana 13 - Viernes**

## Ejercicios

### Ejercicio 1: ThreadPoolExecutor para I/O (35 pts)

```python
from concurrent.futures import ThreadPoolExecutor
import urllib.request

def descargar_url(url: str) -> tuple[str, int]:
    """
    Descarga contenido de una URL.
    Retorna (url, tamaño_en_bytes).
    """
    pass

def descargar_paralelo(urls: list[str], max_workers: int = 5) -> list[tuple]:
    """
    Descarga múltiples URLs en paralelo usando ThreadPoolExecutor.
    Retorna lista de (url, tamaño) para cada URL.
    """
    pass
```

### Ejercicio 2: ProcessPoolExecutor para CPU (35 pts)

```python
from concurrent.futures import ProcessPoolExecutor

def factorizar(n: int) -> list[int]:
    """Retorna la lista de factores primos de n."""
    pass

def factorizar_paralelo(numeros: list[int], max_workers: int = 4) -> dict:
    """
    Factoriza múltiples números en paralelo.
    Retorna {numero: [factores]}.
    """
    pass
```

### Ejercicio 3: Manejo de futuros y timeouts (30 pts)

```python
from typing import Callable

def ejecutar_con_timeout(funcion: Callable, args: tuple, 
                         timeout: float) -> any:
    """
    Ejecuta una función con timeout.
    Retorna el resultado o None si se agota el tiempo.
    """
    pass

def ejecutar_batch_con_progreso(tareas: list[tuple[Callable, tuple]],
                                 max_workers: int = 4) -> list:
    """
    Ejecuta tareas (función, args) mostrando progreso conforme terminan.
    Usa as_completed para procesar resultados en orden de finalización.
    """
    pass
```
