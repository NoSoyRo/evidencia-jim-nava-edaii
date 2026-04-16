# Práctica 9: Ordenamiento Externo

## Objetivos
- Implementar Merge Sort externo para archivos grandes
- Entender manejo de archivos que no caben en memoria
- Medir rendimiento con archivos de diferentes tamaños

## Fecha límite
**Semana 11 - Viernes**

## Contexto

Cuando los datos no caben en memoria RAM, se usa **ordenamiento externo**.
La estrategia típica es:
1. Dividir el archivo en chunks que sí caben en memoria
2. Ordenar cada chunk en memoria y escribir a archivos temporales
3. Fusionar los archivos temporales ordenados

## Ejercicios

### Ejercicio 1: División en chunks (30 pts)

```python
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
    pass
```

### Ejercicio 2: Fusión de archivos ordenados (40 pts)

```python
def merge_archivos(archivos: list[str], salida: str) -> None:
    """
    Fusiona múltiples archivos ordenados en uno solo.
    Usa una cola de prioridad para eficiencia.
    
    Args:
        archivos: Lista de rutas a archivos ordenados
        salida: Ruta al archivo de salida
    """
    pass
```

### Ejercicio 3: Ordenamiento externo completo (30 pts)

```python
def external_merge_sort(archivo: str, salida: str, 
                        memoria_mb: int = 100) -> None:
    """
    Ordena un archivo usando merge sort externo.
    
    Args:
        archivo: Ruta al archivo a ordenar
        salida: Ruta al archivo de salida
        memoria_mb: Memoria disponible en MB
    """
    pass
```

## Archivos de prueba

Se proporcionan archivos de prueba en `datos/`:
- `numeros_1k.txt` - 1,000 números
- `numeros_100k.txt` - 100,000 números
- `numeros_1m.txt` - 1,000,000 números
