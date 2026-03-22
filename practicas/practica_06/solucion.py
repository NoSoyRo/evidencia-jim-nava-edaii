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
    visitados = set()
    pila = [inicio]
    resultado = []

    while len(pila) > 0:
        vertice = pila.pop()

        if vertice not in visitados:
            visitados.add(vertice)
            resultado.append(vertice)

            # Agregar vecinos a la pila (en orden inverso para DFS correcto)
            vecinos = grafo.obtener_vecinos(vertice)
            for vecino in reversed(vecinos): #Para recorrer los vecinos en el orden corrrecto.
                if vecino not in visitados:
                    pila.append(vecino)
    return resultado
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
    visitados = set()
    resultado = []

    def dfs_auxiliar(vertice : int):

        visitados.add(vertice)
        resultado.append(vertice)
        vecinos = grafo.obtener_vecinos(vertice)

        for vecino in vecinos:
            if vecino not in visitados:
                dfs_auxiliar(vecino)
    
    dfs_auxiliar(inicio)
    return resultado

def tiene_ciclo(grafo: Grafo) -> bool:
    """
    Detecta si el grafo tiene ciclos usando DFS.
    
    Args:
        grafo: Grafo a analizar
        
    Returns:
        True si tiene ciclo, False si no
    """
    # TODO: Implementar
    visitados = set()

    #Función auxiliar para DFS con detección de ciclos
    def dfs_ciclo(vertice: int, padre: int) -> bool:
        visitados.add(vertice)
        vecinos = grafo.obtener_vecinos(vertice)

        for vecino in vecinos:
            if vecino not in visitados:
                if dfs_ciclo(vecino, vertice):
                    return True
            elif vecino != padre: #Si el vecino ya fue visitado y no es el padre, entonces hay un ciclo
                return True
        return False
    
    for vertice in grafo.obtener_vertices():
        if vertice not in visitados:
            if dfs_ciclo(vertice, -1):
                return True
            
    return False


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

    resultado = []
    def _recorrernodos(nodo):
        if nodo is not None:
            resultado.append(nodo.valor) #Agregamos el valor del nodo a la lista resultado
            _recorrernodos(nodo.izquierdo) #Recorremos el subárbol izquierdo
            _recorrernodos(nodo.derecho) #Recorremos el subárbol derecho
    

    _recorrernodos(raiz)
    return resultado


def inorden(raiz: NodoArbol) -> list:
    """
    Recorrido inorden: izquierdo, raíz, derecho.
    
    Args:
        raiz: Nodo raíz del árbol
        
    Returns:
        Lista de valores en inorden
    """
    # TODO: Implementar
    resultado = []
    def _recorrernodos(nodo):
        if nodo is not None:
            _recorrernodos(nodo.izquierdo) 
            resultado.append(nodo.valor)
            _recorrernodos(nodo.derecho) 
           
    _recorrernodos(raiz)
    return resultado


def postorden(raiz: NodoArbol) -> list:
    """
    Recorrido postorden: izquierdo, derecho, raíz.
    
    Args:
        raiz: Nodo raíz del árbol
        
    Returns:
        Lista de valores en postorden
    """
    # TODO: Implementar
    resultado = []

    def _recorrernodos(nodo):
        if nodo is not None:
            _recorrernodos(nodo.izquierdo) 
            _recorrernodos(nodo.derecho) 
            resultado.append(nodo.valor) 

    _recorrernodos(raiz)
    return resultado
def nivel_orden(raiz: NodoArbol) -> list:
    """
    Recorrido por niveles (BFS en árbol).
    
    Args:
        raiz: Nodo raíz del árbol
        
    Returns:
        Lista de valores nivel por nivel
    """
    # TODO: Implementar
    if raiz is None:
        return []
        
    resultado = []
    cola = [raiz] 
    
    while len(cola) > 0:
     
        nodo_actual = cola.pop(0)

        resultado.append(nodo_actual.valor)
        
   
        if nodo_actual.izquierdo is not None:
            cola.append(nodo_actual.izquierdo)
            
      
        if nodo_actual.derecho is not None:
            cola.append(nodo_actual.derecho)
            
    return resultado
