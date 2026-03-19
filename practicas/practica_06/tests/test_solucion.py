import os
import sys
import collections

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
sys.path.insert(0, ROOT)

from solucion import Grafo, NodoArbol, dfs, dfs_recursivo, tiene_ciclo
from solucion import preorden, inorden, postorden, nivel_orden


def test_dfs_properties():
    g = Grafo(dirigido=False)
    # Grafo: 1 - 2, 1 - 3, 3 - 4
    g.agregar_arista(1, 2)
    g.agregar_arista(1, 3)
    g.agregar_arista(3, 4)

    it = dfs(g, 1)
    rec = dfs_recursivo(g, 1)

    # Ambos deben empezar por el inicio
    assert it[0] == 1
    assert rec[0] == 1

    # Deben visitar exactamente los vértices alcanzables: {1,2,3,4}
    assert set(it) == {1, 2, 3, 4}
    assert set(rec) == {1, 2, 3, 4}

    # No deben contener duplicados
    assert len(it) == len(set(it))
    assert len(rec) == len(set(rec))


def test_tiene_ciclo_true_and_false():
    # Grafo acíclico
    g1 = Grafo(dirigido=True)
    g1.agregar_arista(1, 2)
    g1.agregar_arista(2, 3)
    assert tiene_ciclo(g1) is False

    # Grafo con ciclo 1->2->3->1
    g2 = Grafo(dirigido=True)
    g2.agregar_arista(1, 2)
    g2.agregar_arista(2, 3)
    g2.agregar_arista(3, 1)
    assert tiene_ciclo(g2) is True


def build_sample_tree():
    #      1
    #     / \
    #    2   3
    #   / \
    #  4   5
    a = NodoArbol(1)
    a.izquierdo = NodoArbol(2)
    a.derecho = NodoArbol(3)
    a.izquierdo.izquierdo = NodoArbol(4)
    a.izquierdo.derecho = NodoArbol(5)
    return a


def test_tree_traversals():
    raiz = build_sample_tree()

    assert preorden(raiz) == [1, 2, 4, 5, 3]
    assert inorden(raiz) == [4, 2, 5, 1, 3]
    assert postorden(raiz) == [4, 5, 2, 3, 1]
    assert nivel_orden(raiz) == [1, 2, 3, 4, 5]
