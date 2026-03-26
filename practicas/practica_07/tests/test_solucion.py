import os
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
sys.path.insert(0, ROOT)

from solucion import BST


def build_bst(values: list[int]) -> BST:
    bst = BST()
    for v in values:
        bst.insertar(v)
    return bst


def test_empty_tree_basics():
    bst = BST()

    assert bst.buscar(10) is False
    assert (10 in bst) is False

    assert bst.minimo() is None
    assert bst.maximo() is None
    assert bst.inorden() == []
    assert bst.altura() == 0


def test_insert_and_search_and_inorder():
    # Classic BST shape
    values = [8, 3, 10, 1, 6, 14, 4, 7, 13]
    bst = build_bst(values)

    for v in values:
        assert bst.buscar(v) is True
        assert (v in bst) is True

    assert bst.buscar(999) is False
    assert (999 in bst) is False

    assert bst.inorden() == sorted(values)


def test_min_and_max():
    values = [5, 2, 8, 1, 3, 7, 9]
    bst = build_bst(values)

    assert bst.minimo() == 1
    assert bst.maximo() == 9


def test_altura_simple():
    # Depending on definition, an empty tree has height 0.
    # We'll assume a single-node tree has height 1.
    bst = BST()
    bst.insertar(10)
    assert bst.altura() == 1

    # This insertion order creates a skewed tree to the right
    bst2 = build_bst([1, 2, 3, 4])
    assert bst2.altura() == 4


def test_eliminar_leaf_node():
    # Remove a leaf
    bst = build_bst([5, 3, 7])
    bst.eliminar(3)

    assert bst.buscar(3) is False
    assert bst.inorden() == [5, 7]


def test_eliminar_node_with_one_child():
    # 5
    #  \
    #   7
    #  /
    # 6
    bst = build_bst([5, 7, 6])
    bst.eliminar(7)

    assert bst.buscar(7) is False
    assert bst.inorden() == [5, 6]


def test_eliminar_node_with_two_children_uses_successor_or_predecessor():
    # Removing 3 from this BST implies two children (1 and 6)
    values = [8, 3, 10, 1, 6, 14, 4, 7, 13]
    bst = build_bst(values)

    bst.eliminar(3)

    assert bst.buscar(3) is False
    expected = sorted([v for v in values if v != 3])
    assert bst.inorden() == expected


def test_eliminar_root_various_cases():
    # Root with one child
    bst = build_bst([10, 5])
    bst.eliminar(10)
    assert bst.inorden() == [5]
    assert bst.minimo() == 5
    assert bst.maximo() == 5

    # Root with two children
    values = [10, 5, 15, 12, 18]
    bst2 = build_bst(values)
    bst2.eliminar(10)
    assert bst2.buscar(10) is False
    expected = sorted([v for v in values if v != 10])
    assert bst2.inorden() == expected


def test_eliminar_nonexistent_is_noop():
    values = [5, 2, 8]
    bst = build_bst(values)

    bst.eliminar(999)
    assert bst.inorden() == sorted(values)
