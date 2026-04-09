# Práctica 8: Manejo de Archivos en Python

## Objetivos
- Trabajar con archivos de texto y binarios
- Implementar operaciones de lectura y escritura
- Manejar archivos CSV y JSON

## Fecha límite
**Semana 10 - Viernes**

## Ejercicios

### Ejercicio 1: Archivos de texto (30 pts)

```python
def contar_lineas(archivo: str) -> int:
    """Cuenta el número de líneas en un archivo de texto."""
    pass

def contar_palabras(archivo: str) -> int:
    """Cuenta el número de palabras en un archivo de texto."""
    pass

def buscar_en_archivo(archivo: str, patron: str) -> list[int]:
    """
    Busca un patrón y retorna los números de línea donde aparece.
    """
    pass
```

### Ejercicio 2: Archivos CSV (35 pts)

```python
def leer_csv(archivo: str) -> list[dict]:
    """
    Lee un CSV y retorna lista de diccionarios.
    La primera fila son los encabezados.
    """
    pass

def escribir_csv(archivo: str, datos: list[dict]) -> None:
    """Escribe una lista de diccionarios a un archivo CSV."""
    pass

def filtrar_csv(archivo_entrada: str, archivo_salida: str, 
                columna: str, valor: str) -> int:
    """
    Filtra filas de un CSV donde columna == valor.
    Retorna el número de filas que cumplen el criterio.
    """
    pass
```

### Ejercicio 3: Archivos JSON (35 pts)

```python
def leer_json(archivo: str) -> dict:
    """Lee un archivo JSON y retorna el diccionario."""
    pass

def escribir_json(archivo: str, datos: dict) -> None:
    """Escribe un diccionario a un archivo JSON formateado."""
    pass

def merge_json(archivos: list[str], salida: str) -> None:
    """Combina múltiples archivos JSON en uno solo."""
    pass
```
