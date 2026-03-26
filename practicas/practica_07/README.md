# Práctica 7: Árbol Binario de Búsqueda (BST)

## Objetivos
- Implementar un BST completo
- Implementar operaciones de inserción, búsqueda y eliminación
- Entender propiedades del BST

## Fecha límite
**Semana 8 - Viernes**

## Ejercicios

### Ejercicio único: BST completo (100 pts)

```python
class NodoBST:
    def __init__(self, clave: int):
        self.clave = clave
        self.izquierdo = None
        self.derecho = None

class BST:
    def __init__(self):
        self.raiz = None
    
    def insertar(self, clave: int) -> None:
        """Inserta una clave en el BST."""
        pass
    
    def buscar(self, clave: int) -> bool:
        """Retorna True si la clave existe, False si no."""
        pass
    
    def eliminar(self, clave: int) -> None:
        """Elimina una clave del BST."""
        pass
    
    def minimo(self) -> int:
        """Retorna el valor mínimo del árbol."""
        pass
    
    def maximo(self) -> int:
        """Retorna el valor máximo del árbol."""
        pass
    
    def inorden(self) -> list[int]:
        """Retorna lista ordenada de claves."""
        pass
    
    def altura(self) -> int:
        """Retorna la altura del árbol."""
        pass
```

## Rúbrica

| Operación | Puntos |
|-----------|--------|
| Insertar | 20 |
| Buscar | 15 |
| Eliminar | 30 |
| Mínimo/Máximo | 10 |
| Inorden | 10 |
| Altura | 15 |
