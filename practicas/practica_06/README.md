# Práctica 6: DFS y Recorridos de Árboles

## Objetivos
- Implementar DFS (Búsqueda en profundidad)
- Implementar recorridos de árboles binarios
- Detectar ciclos en grafos

## Fecha límite
**Semana 7 - Viernes**

## Ejercicios

### Ejercicio 1: DFS (35 pts)

```python
def dfs(grafo: Grafo, inicio: int) -> list[int]:
    """DFS iterativo usando pila."""
    pass

def dfs_recursivo(grafo: Grafo, inicio: int) -> list[int]:
    """DFS recursivo."""
    pass
```

### Ejercicio 2: Detección de ciclos (25 pts)

```python
def tiene_ciclo(grafo: Grafo) -> bool:
    """Detecta si el grafo tiene ciclos usando DFS."""
    pass
```

### Ejercicio 3: Árbol binario y recorridos (40 pts)

```python
class NodoArbol:
    def __init__(self, valor):
        self.valor = valor
        self.izquierdo = None
        self.derecho = None

def preorden(raiz: NodoArbol) -> list:
    """Recorrido preorden: raíz, izquierdo, derecho."""
    pass

def inorden(raiz: NodoArbol) -> list:
    """Recorrido inorden: izquierdo, raíz, derecho."""
    pass

def postorden(raiz: NodoArbol) -> list:
    """Recorrido postorden: izquierdo, derecho, raíz."""
    pass

def nivel_orden(raiz: NodoArbol) -> list:
    """Recorrido por niveles (BFS en árbol)."""
    pass
```
