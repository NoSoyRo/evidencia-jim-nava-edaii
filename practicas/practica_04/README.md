# Práctica 4: Tablas Hash

## Objetivos
- Implementar una tabla hash con encadenamiento
- Implementar funciones hash básicas
- Manejar colisiones correctamente

## Fecha límite
**Semana 4 - Viernes**

## Ejercicios

Esta práctica contiene tres tareas. Implementa lo siguiente en `solucion.py`:

1) Búsqueda lineal (20 pts)

```python
def linear_search(arr: list, target: any) -> int:
    """Retorna el índice de target en arr o -1 si no se encuentra."""
```

2) Búsqueda binaria (30 pts)

```python
def binary_search(arr: list, target: any) -> int:
    """Asume que arr está ordenado. Retorna el índice de target o -1."""
```

3) Tabla hash con encadenamiento (50 pts)

Implementa una clase `HashTable` con el siguiente comportamiento:

- `hash_function(key: str, size: int) -> int`: suma de códigos de caracteres módulo tamaño.
- `HashTable.insert(key, value)`: insertar o actualizar.
- `HashTable.search(key)`: retornar valor o None.
- `HashTable.delete(key)`: eliminar clave, retornar True si se eliminó, False en caso contrario.
- `HashTable.__contains__(key)`: soportar `key in table`.
- `HashTable.load_factor()`: número actual de elementos / tamaño de la tabla.
- `HashTable.resize(new_size)`: redimensionar y rehacer hash de los elementos existentes.

Coloca tus implementaciones en `solucion.py`. Las pruebas están en `tests/` y serán ejecutadas por CI.

---
Puedes ejecutar las pruebas localmente desde la raíz del repositorio:

```bash
python -m pytest practicas/practica_04/tests -q
```
