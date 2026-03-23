# Práctica 5: Grafos y BFS
# Nombre: 
# Número de cuenta:

from collections import deque


class Grafo:
    """Grafo implementado con lista de adyacencia."""
    
    def __init__(self, dirigido: bool = False):
        """
        Inicializa un grafo vacío.
       
        Args:
            dirigido: True si el grafo es dirigido, False si no
        """
        # TODO: Implementar
        self.dirigido = dirigido
        self.adyacencia = {}
    
    def agregar_vertice(self, v: int) -> None:
        """Agrega un vértice al grafo."""
        # TODO: Implementar
        if v not in self.adyacencia:
            self.adyacencia[v] = []
    
    def agregar_arista(self, u: int, v: int) -> None:
        """
        Agrega una arista entre u y v.
        Si el grafo no es dirigido, agrega en ambas direcciones.
        """
        # TODO: Implementar
       #Asegurar que existan los vértices antes de agregar la arista
        if u not in self.adyacencia:
           self.adyacencia[u] = []
        if v not in self.adyacencia:
           self.adyacencia[v] = []
        
        self.adyacencia[u].append(v)
        if not self.dirigido:
            self.adyacencia[v].append(u)
    
    
    def obtener_vecinos(self, v: int) -> list[int]:
        """Retorna la lista de vecinos del vértice v."""
        # TODO: Implementar
        #Si el vértice no existe, retornar lista vacía
        if v in self.adyacencia:
            return self.adyacencia[v]
        return []
    
    def existe_arista(self, u: int, v: int) -> bool:
        """Verifica si existe una arista de u a v."""
        # TODO: Implementar
        if u in self.adyacencia:
            if v in self.adyacencia[u]:
             return True 
        return False
    
    def obtener_vertices(self) -> list[int]:
        """Retorna lista de todos los vértices."""
        # TODO: Implementar
        return list(self.adyacencia.keys())


def bfs(grafo: Grafo, inicio: int) -> list[int]:
    """
    Recorrido BFS desde el vértice inicio.
    
    Args:
        grafo: Grafo a recorrer
        inicio: Vértice inicial
        
    Returns:
        Lista de vértices en orden de visita BFS
    """
    # TODO: Implementar
    #Si el vértice inicial no existe, retornar lista vacía
    if inicio not in grafo.adyacencia:
        return []
    
    #Creamos tres estructuras: una cola para los vértices a visitar, un conjunto para los visitados y una lista para el orden de visita
    visitados = []
    encolados = [inicio]
    cola = [inicio]
    while len(cola) > 0:
        #Como es una cola, sacamos el primer elemento
        nodo_actual = cola.pop(0)
        #Marcamos el nodo actual como visitado
        visitados.append(nodo_actual)
        #Obtenemos los vecinos del nodo actual
        vecinos = grafo.obtener_vecinos(nodo_actual)
        for vecino in vecinos:
            #Si el vecino no ha sido encolado, lo agregamos a la cola y a los encolados
            if vecino not in encolados:
                encolados.append(vecino)
                cola.append(vecino)
                
    return visitados


def bfs_camino(grafo: Grafo, inicio: int, fin: int) -> list[int]:
    """
    Encuentra el camino más corto entre inicio y fin usando BFS.
    
    Args:
        grafo: Grafo a recorrer
        inicio: Vértice inicial
        fin: Vértice destino
        
    Returns:
        Lista de vértices del camino, o lista vacía si no existe
    """
    # TODO: Implementar
    #Si el vértice inicial o final no existe, retornar lista vacía
    if inicio == fin:
        return [inicio]
    
    #En la cola se guardarán las listas
    cola = [[inicio]]
    visitados = [inicio]
    
    while len(cola) > 0:
        camino_actual = cola.pop(0)
        nodo_actual = camino_actual[-1]
        
        if nodo_actual == fin:
            return camino_actual
        
        vecinos = grafo.obtener_vecinos(nodo_actual)
        for vecino in vecinos:
            if vecino not in visitados:
                visitados.append(vecino)
                nuevo_camino = camino_actual + [vecino]
                cola.append(nuevo_camino)
    return []


def niveles_bfs(grafo: Grafo, inicio: int) -> dict[int, int]:
    """
    Calcula la distancia desde inicio a cada vértice alcanzable.
    
    Args:
        grafo: Grafo a analizar
        inicio: Vértice inicial
        
    Returns:
        Diccionario {vertice: distancia}
    """
    # TODO: Implementar
    distancias = {inicio: 0}
    cola = [inicio]
    
    while len(cola) > 0:
        nodo = cola.pop(0)
        for vecino in grafo.obtener_vecinos(nodo):
            if vecino not in distancias:
                distancias[vecino] = distancias[nodo] + 1
                cola.append(vecino)
    
    return distancias
