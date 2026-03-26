# Práctica 7: Árbol Binario de Búsqueda (BST)
# Nombre: 
# Número de cuenta:

from typing import Optional


class NodoBST:
    """Nodo de un árbol binario de búsqueda."""
    
    def __init__(self, clave: int):
        self.clave = clave
        self.izquierdo: Optional[NodoBST] = None
        self.derecho: Optional[NodoBST] = None


class BST:
    """Árbol Binario de Búsqueda."""
    
    def __init__(self):
        self.raiz: Optional[NodoBST] = None
    
    def insertar(self, clave: int) -> None:
        """
        Inserta una clave en el BST.
        
        Args:
            clave: Valor a insertar
        """
        # TODO: Implementar
        pass
    
    def buscar(self, clave: int) -> bool:
        """
        Busca una clave en el BST.
        
        Args:
            clave: Valor a buscar
            
        Returns:
            True si existe, False si no
        """
        # TODO: Implementar
        pass
    
    def eliminar(self, clave: int) -> None:
        """
        Elimina una clave del BST.
        
        Args:
            clave: Valor a eliminar
        """
        # TODO: Implementar
        pass
    
    def minimo(self) -> Optional[int]:
        """
        Encuentra el valor mínimo del árbol.
        
        Returns:
            Valor mínimo o None si el árbol está vacío
        """
        # TODO: Implementar
        pass
    
    def maximo(self) -> Optional[int]:
        """
        Encuentra el valor máximo del árbol.
        
        Returns:
            Valor máximo o None si el árbol está vacío
        """
        # TODO: Implementar
        pass
    
    def inorden(self) -> list[int]:
        """
        Recorrido inorden del árbol.
        
        Returns:
            Lista de claves en orden ascendente
        """
        # TODO: Implementar
        pass
    
    def altura(self) -> int:
        """
        Calcula la altura del árbol.
        
        Returns:
            Altura del árbol (0 si está vacío)
        """
        # TODO: Implementar
        pass
    
    def __contains__(self, clave: int) -> bool:
        """Permite usar 'in' operator."""
        return self.buscar(clave)
