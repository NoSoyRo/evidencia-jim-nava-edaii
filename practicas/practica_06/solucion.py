# Práctica 6: DFS y Recorridos de Árboles
# Nombre: 
# Número de cuenta:

from typing import Any


# Importar la clase Grafo de la práctica anterior o redefinir aquí
class Grafo:
    def __init__(self, dirigido: bool = False):
        self.dirigido = dirigido
        self.adyacencia = {}
    
    def agregar_vertice(self, v: int) -> None:
        if v not in self.adyacencia:
            self.adyacencia[v] = []
    
    def agregar_arista(self, u: int, v: int) -> None:
        self.agregar_vertice(u)
        self.agregar_vertice(v)
        self.adyacencia[u].append(v)
        if not self.dirigido:
            self.adyacencia[v].append(u)
    
    def obtener_vecinos(self, v: int) -> list[int]:
        return self.adyacencia.get(v, [])
    
    def obtener_vertices(self) -> list[int]:
        return list(self.adyacencia.keys())


# ============== DFS ==============

def dfs(grafo: Grafo, inicio: int) -> list[int]:
    """
    DFS iterativo usando pila.
    
    Args:
        grafo: Grafo a recorrer
        inicio: Vértice inicial
        
    Returns:
        Lista de vértices en orden de visita DFS
    """
    # TODO: Implementar
    pass


def dfs_recursivo(grafo: Grafo, inicio: int) -> list[int]:
    """
    DFS recursivo.
    
    Args:
        grafo: Grafo a recorrer
        inicio: Vértice inicial
        
    Returns:
        Lista de vértices en orden de visita DFS
    """
    # TODO: Implementar
    pass


def tiene_ciclo(grafo: Grafo) -> bool:
    """
    Detecta si el grafo tiene ciclos usando DFS.
    
    Args:
        grafo: Grafo a analizar
        
    Returns:
        True si tiene ciclo, False si no
    """
    # TODO: Implementar
    pass


# ============== ÁRBOLES BINARIOS ==============

class NodoArbol:
    """Nodo de un árbol binario."""
    
    def __init__(self, valor: Any):
        self.valor = valor
        self.izquierdo = None
        self.derecho = None


def preorden(raiz: NodoArbol) -> list:
    """
    Recorrido preorden: raíz, izquierdo, derecho.
    
    Args:
        raiz: Nodo raíz del árbol
        
    Returns:
        Lista de valores en preorden
    """
    # TODO: Implementar
    pass


def inorden(raiz: NodoArbol) -> list:
    """
    Recorrido inorden: izquierdo, raíz, derecho.
    
    Args:
        raiz: Nodo raíz del árbol
        
    Returns:
        Lista de valores en inorden
    """
    # TODO: Implementar
    pass


def postorden(raiz: NodoArbol) -> list:
    """
    Recorrido postorden: izquierdo, derecho, raíz.
    
    Args:
        raiz: Nodo raíz del árbol
        
    Returns:
        Lista de valores en postorden
    """
    # TODO: Implementar
    pass


def nivel_orden(raiz: NodoArbol) -> list:
    """
    Recorrido por niveles (BFS en árbol).
    
    Args:
        raiz: Nodo raíz del árbol
        
    Returns:
        Lista de valores nivel por nivel
    """
    # TODO: Implementar
    pass
