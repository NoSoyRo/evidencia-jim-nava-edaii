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
        if self.raiz is None:
            self.raiz = NodoBST(clave)
        else:
            self._insertar_recursivo(self.raiz, clave)
    

    def _insertar_recursivo(self, nodo: NodoBST, clave: int) -> None:
        if clave < nodo.clave:
            if nodo.izquierdo is None:
                nodo.izquierdo = NodoBST(clave)
            else:
                self._insertar_recursivo(nodo.izquierdo, clave)
        elif clave > nodo.clave:
            if nodo.derecho is None:
                nodo.derecho = NodoBST(clave)
            else:
                self._insertar_recursivo(nodo.derecho, clave)
        # Si la clave ya existe, no hacemos nada (no se permiten duplicados)
    def buscar(self, clave: int) -> bool:
        """
        Busca una clave en el BST.
        
        Args:
            clave: Valor a buscar
            
        Returns:
            True si existe, False si no
        """
        # TODO: Implementar
        return self._buscar_recursivo(self.raiz, clave)
    
    def _buscar_recursivo(self, nodo: Optional[NodoBST], clave: int) -> bool:
        if nodo is None:
            return False
        if clave == nodo.clave:
            return True
        if clave < nodo.clave:
            return self._buscar_recursivo(nodo.izquierdo, clave)
        else:
            return self._buscar_recursivo(nodo.derecho, clave)

    def eliminar(self, clave: int) -> None:
        """
        Elimina una clave del BST.
        
        Args:
            clave: Valor a eliminar
        """
        # TODO: Implementar
        self.raiz = self._eliminar_recursivo(self.raiz, clave)
    
    def _eliminar_recursivo(self, nodo: Optional[NodoBST], clave: int) -> Optional[NodoBST]:
        if nodo is None:
            return None
        if clave < nodo.clave:
            nodo.izquierdo = self._eliminar_recursivo(nodo.izquierdo, clave)
        elif clave > nodo.clave:
            nodo.derecho = self._eliminar_recursivo(nodo.derecho, clave)
        else:  # nodo a eliminar encontrado
            if nodo.izquierdo is None:
                return nodo.derecho
            elif nodo.derecho is None:
                return nodo.izquierdo
            else:
                # Nodo con dos hijos: obtener el sucesor inorden
                sucesor = self._minimo_nodo(nodo.derecho)
                nodo.clave = sucesor.clave
                nodo.derecho = self._eliminar_recursivo(nodo.derecho, sucesor.clave)
        return nodo
    
    def minimo(self) -> Optional[int]:
        """
        Encuentra el valor mínimo del árbol.
        
        Returns:
            Valor mínimo o None si el árbol está vacío
        """
        # TODO: Implementar
        if self.raiz is None:
            return None
        return self._minimo_nodo(self.raiz).clave
    
    def _minimo_nodo(self, nodo: NodoBST) -> NodoBST:
        actual = nodo
        while actual.izquierdo is not None:
            actual = actual.izquierdo   
        return actual
    
    def maximo(self) -> Optional[int]:
        """
        Encuentra el valor máximo del árbol.
        
        Returns:
            Valor máximo o None si el árbol está vacío
        """
        # TODO: Implementar
        if self.raiz is None:
            return None
        actual = self.raiz
        while actual.derecho is not None:
            actual = actual.derecho
        return actual.clave

    def inorden(self) -> list[int]:
        """
        Recorrido inorden del árbol.
        
        Returns:
            Lista de claves en orden ascendente
        """
        # TODO: Implementar
        lista = []
        self._inorden_recursivo(self.raiz, lista)
        return lista
    def _inorden_recursivo(self, nodo: Optional[NodoBST], lista: list[int]) -> None:
        if nodo is not None:
            self._inorden_recursivo(nodo.izquierdo, lista)
            lista.append(nodo.clave)
            self._inorden_recursivo(nodo.derecho, lista)
    def altura(self) -> int:
        """
        Calcula la altura del árbol.
        
        Returns:
            Altura del árbol (0 si está vacío)
        """
        # TODO: Implementar
        return self._altura_recursiva(self.raiz)
    
    def _altura_recursiva(self, nodo: Optional[NodoBST]) -> int:
        if nodo is None:
            return 0
        altura_izquierda = self._altura_recursiva(nodo.izquierdo)
        altura_derecha = self._altura_recursiva(nodo.derecho)
        return max(altura_izquierda, altura_derecha) + 1
    
    def __contains__(self, clave: int) -> bool:
        """Permite usar 'in' operator."""
        return self.buscar(clave)
