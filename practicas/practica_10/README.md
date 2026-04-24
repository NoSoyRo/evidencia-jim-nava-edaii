# Práctica 10: multiprocessing.Pool

## Objetivos
- Usar multiprocessing.Pool para paralelizar tareas
- Comparar map, starmap y apply_async
- Medir speedup real

## Fecha límite
**Semana 12 - Viernes**

## Ejercicios

### Ejercicio 1: Pool.map básico (30 pts)

```python
from multiprocessing import Pool

def es_primo(n: int) -> bool:
    """Verifica si n es primo."""
    pass

def encontrar_primos_paralelo(limite: int, num_procesos: int = 4) -> list[int]:
    """
    Encuentra todos los primos hasta limite usando Pool.map.
    """
    pass
```

### Ejercicio 2: Pool.starmap con múltiples argumentos (30 pts)

```python
def procesar_rango(inicio: int, fin: int, funcion: str) -> float:
    """
    Aplica una función a un rango de números.
    funcion puede ser: 'suma', 'producto', 'suma_cuadrados'
    """
    pass

def calcular_paralelo(n: int, funcion: str, num_procesos: int = 4) -> float:
    """
    Divide el rango [1, n] entre procesos y combina resultados.
    Usa Pool.starmap.
    """
    pass
```

### Ejercicio 3: Comparación secuencial vs paralelo (40 pts)

```python
def comparar_rendimiento(n: int) -> dict:
    """
    Compara tiempo de ejecución secuencial vs paralelo.
    
    Returns:
        {
            'secuencial': tiempo_secuencial,
            'paralelo_2': tiempo_2_procesos,
            'paralelo_4': tiempo_4_procesos,
            'paralelo_8': tiempo_8_procesos,
            'speedup_2': speedup_2,
            'speedup_4': speedup_4,
            'speedup_8': speedup_8
        }
    """
    pass
```

## Notas sobre GIL

- El GIL (Global Interpreter Lock) limita threading para CPU-bound
- multiprocessing crea procesos separados, evitando el GIL
- El overhead de crear procesos puede ser significativo para tareas pequeñas
