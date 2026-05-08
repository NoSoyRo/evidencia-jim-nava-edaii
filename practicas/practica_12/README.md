# Práctica 12: Patrón Map-Reduce

## Objetivos
- Implementar el patrón Map-Reduce
- Procesar grandes volúmenes de datos en paralelo
- Aplicar a problemas reales de análisis de texto

## Fecha límite
**Semana 14 - Viernes**

## Contexto

Map-Reduce es un patrón de programación paralela que consta de dos fases:
1. **Map**: Aplica una función a cada elemento, produciendo pares (clave, valor)
2. **Reduce**: Agrupa por clave y combina los valores

## Ejercicios

### Ejercicio 1: Map-Reduce básico (30 pts)

```python
from multiprocessing import Pool
from collections import defaultdict

def map_function(documento: str) -> list[tuple[str, int]]:
    """
    Fase Map: dado un documento, retorna lista de (palabra, 1).
    """
    pass

def reduce_function(pares: list[tuple[str, int]]) -> dict[str, int]:
    """
    Fase Reduce: agrupa pares por clave y suma valores.
    """
    pass

def map_reduce(documentos: list[str], num_workers: int = 4) -> dict[str, int]:
    """
    Implementación completa de Map-Reduce para contar palabras.
    """
    pass
```

### Ejercicio 2: Análisis de logs (35 pts)

```python
def map_logs(linea: str) -> tuple[str, dict]:
    """
    Parsea una línea de log y extrae (ip, {requests: 1, bytes: n}).
    Formato: IP - - [fecha] "método url" código bytes
    """
    pass

def reduce_logs(datos: list[tuple[str, dict]]) -> dict[str, dict]:
    """
    Agrupa estadísticas por IP.
    """
    pass

def analizar_logs(archivo_log: str, num_workers: int = 4) -> dict:
    """
    Analiza un archivo de logs Apache y retorna estadísticas por IP.
    """
    pass
```

### Ejercicio 3: Índice invertido (35 pts)

```python
def crear_indice_invertido(documentos: dict[str, str],
                           num_workers: int = 4) -> dict[str, list[str]]:
    """
    Crea un índice invertido: {palabra: [lista de documentos]}.
    
    Args:
        documentos: {nombre_doc: contenido}
        
    Returns:
        {palabra: [docs donde aparece]}
    """
    pass

def buscar_en_indice(indice: dict, query: str) -> list[str]:
    """
    Busca documentos que contengan todas las palabras del query.
    """
    pass
```
