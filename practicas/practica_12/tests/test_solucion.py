import pytest
import sys
from pathlib import Path

# Agregar el directorio raíz al path para las importaciones
sys.path.insert(0, str(Path(__file__).parent.parent.parent.parent))

from practicas.practica_12.solucion import (
    map_function,
    reduce_function,
    map_reduce,
    map_logs,
    reduce_logs,
    analizar_logs,
    crear_indice_invertido,
    buscar_en_indice,
)


# --- Map-Reduce básico: map_function ---


def test_map_function_tokens_y_conteos():
    """Palabras en minúsculas: letras, dígitos y _ (\\w+); una tupla (token, 1) por aparición."""
    assert map_function("a, b.") == [("a", 1), ("b", 1)]


def test_map_function_vacío():
    assert map_function("") == []


def test_map_function_unicode():
    assert map_function("El niño") == [("el", 1), ("niño", 1)]


def test_map_function_varias_apariciones():
    assert map_function("sol sol luna") == [("sol", 1), ("sol", 1), ("luna", 1)]


# --- reduce_function ---


def test_reduce_function_suma_por_clave():
    pares = [("a", 1), ("b", 1), ("a", 1)]
    assert reduce_function(pares) == {"a": 2, "b": 1}


def test_reduce_function_vacío():
    assert reduce_function([]) == {}


def test_reduce_function_valores_mayores_a_uno():
    assert reduce_function([("x", 2), ("x", 3)]) == {"x": 5}


# --- map_reduce ---


def test_map_reduce_consistente_con_map_y_reduce():
    documentos = [
        "el gato y el perro",
        "el gato duerme",
    ]
    pares = [p for doc in documentos for p in map_function(doc)]
    esperado = reduce_function(pares)
    assert map_reduce(documentos, num_workers=2) == esperado


def test_map_reduce_lista_vacía():
    assert map_reduce([], num_workers=2) == {}


def test_map_reduce_mismo_resultado_varios_workers():
    docs = ["uno dos tres", "dos tres cuatro"]
    ref = reduce_function([p for d in docs for p in map_function(d)])
    assert map_reduce(docs, num_workers=1) == ref
    assert map_reduce(docs, num_workers=4) == ref


# --- map_logs ---


def test_map_logs_linea_apache():
    linea = (
        '192.0.2.10 - - [07/May/2026:10:00:00 +0000] '
        '"GET /index.html HTTP/1.1" 200 1234'
    )
    ip, stats = map_logs(linea)
    assert ip == "192.0.2.10"
    assert stats == {"requests": 1, "bytes": 1234}


def test_map_logs_otro_metodo():
    linea = (
        '10.0.0.5 - - [07/May/2026:11:22:33 +0000] '
        '"POST /api/data HTTP/1.1" 201 0'
    )
    ip, stats = map_logs(linea)
    assert ip == "10.0.0.5"
    assert stats == {"requests": 1, "bytes": 0}


# --- reduce_logs ---


def test_reduce_logs_agrega_por_ip():
    datos = [
        ("1.1.1.1", {"requests": 1, "bytes": 100}),
        ("1.1.1.1", {"requests": 1, "bytes": 200}),
        ("2.2.2.2", {"requests": 1, "bytes": 50}),
    ]
    out = reduce_logs(datos)
    assert out["1.1.1.1"] == {"total_requests": 2, "total_bytes": 300}
    assert out["2.2.2.2"] == {"total_requests": 1, "total_bytes": 50}


def test_reduce_logs_una_entrada():
    datos = [("8.8.8.8", {"requests": 1, "bytes": 42})]
    assert reduce_logs(datos) == {
        "8.8.8.8": {"total_requests": 1, "total_bytes": 42},
    }


def test_reduce_logs_vacío():
    assert reduce_logs([]) == {}


# --- analizar_logs ---


def test_analizar_logs_archivo(tmp_path):
    log = tmp_path / "access.log"
    log.write_text(
        '127.0.0.1 - - [07/May/2026:10:00:00] "GET / HTTP/1.1" 200 100\n'
        '127.0.0.1 - - [07/May/2026:10:00:01] "POST /x HTTP/1.1" 500 0\n'
        '203.0.113.7 - - [07/May/2026:10:00:02] "GET /y HTTP/1.1" 404 17\n',
        encoding="utf-8",
    )
    stats = analizar_logs(str(log), num_workers=2)
    assert stats["127.0.0.1"]["total_requests"] == 2
    assert stats["127.0.0.1"]["total_bytes"] == 100
    assert stats["203.0.113.7"]["total_requests"] == 1
    assert stats["203.0.113.7"]["total_bytes"] == 17


def test_analizar_logs_archivo_vacío(tmp_path):
    log = tmp_path / "empty.log"
    log.write_text("", encoding="utf-8")
    assert analizar_logs(str(log), num_workers=2) == {}


# --- índice invertido ---


def test_crear_indice_invertido_basico():
    documentos = {
        "doc_a.txt": "hola mundo",
        "doc_b.txt": "hola adiós",
        "doc_c.txt": "mundo",
    }
    indice = crear_indice_invertido(documentos, num_workers=2)
    assert sorted(indice["hola"]) == ["doc_a.txt", "doc_b.txt"]
    assert sorted(indice["mundo"]) == ["doc_a.txt", "doc_c.txt"]
    assert indice["adiós"] == ["doc_b.txt"]


def test_crear_indice_invertido_sin_documentos():
    assert crear_indice_invertido({}, num_workers=2) == {}


def test_crear_indice_invertido_palabra_repetida_en_doc():
    documentos = {"solo.txt": "test test test"}
    indice = crear_indice_invertido(documentos, num_workers=1)
    assert indice["test"] == ["solo.txt"]


def test_buscar_en_indice_intersección():
    documentos = {
        "a.txt": "python map reduce",
        "b.txt": "python solo",
        "c.txt": "reduce map",
    }
    indice = crear_indice_invertido(documentos, num_workers=2)
    assert sorted(buscar_en_indice(indice, "python map")) == ["a.txt"]


def test_buscar_en_indice_una_palabra():
    documentos = {"x.txt": "alfa beta", "y.txt": "alfa gamma"}
    indice = crear_indice_invertido(documentos, num_workers=2)
    assert sorted(buscar_en_indice(indice, "beta")) == ["x.txt"]


def test_buscar_en_indice_sin_coincidencias():
    indice = {"foo": ["a.txt"]}
    assert buscar_en_indice(indice, "foo bar inexistente") == []


def test_buscar_en_indice_query_vacía():
    indice = {"x": ["a.txt"]}
    assert buscar_en_indice(indice, "   ") == []
