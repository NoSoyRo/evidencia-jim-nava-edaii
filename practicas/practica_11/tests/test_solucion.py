import pytest
import sys
import time
from pathlib import Path
from unittest.mock import MagicMock, patch

# Agregar el directorio raíz al path para las importaciones
sys.path.insert(0, str(Path(__file__).parent.parent.parent.parent))

from practicas.practica_11.solucion import (
    descargar_url,
    descargar_paralelo,
    factorizar,
    factorizar_paralelo,
    ejecutar_con_timeout,
    ejecutar_batch_con_progreso,
)


# --- Tests para descargar_url ---


class _FakeResponse:
    def __init__(self, body: bytes):
        self._body = body

    def read(self) -> bytes:
        return self._body

    def __enter__(self):
        return self

    def __exit__(self, *args):
        return False


@patch("practicas.practica_11.solucion.urllib.request.urlopen")
def test_descargar_url_tamaño(mock_urlopen):
    """Descarga simulada: retorna (url, tamaño en bytes)."""
    cuerpo = b"contenido-de-prueba"
    mock_urlopen.return_value = _FakeResponse(cuerpo)
    url = "https://ejemplo.test/recurso"
    resultado = descargar_url(url)
    assert resultado == (url, len(cuerpo))
    mock_urlopen.assert_called_once()


@patch("practicas.practica_11.solucion.urllib.request.urlopen")
def test_descargar_url_vacío(mock_urlopen):
    """Cuerpo vacío: tamaño 0."""
    mock_urlopen.return_value = _FakeResponse(b"")
    url = "https://ejemplo.test/vacio"
    assert descargar_url(url) == (url, 0)


# --- Tests para descargar_paralelo ---


@patch("practicas.practica_11.solucion.urllib.request.urlopen")
def test_descargar_paralelo_varias_urls(mock_urlopen):
    """Una entrada por URL; orden de resultados puede variar."""

    def fake_open(url, *args, **kwargs):
        s = str(url)
        return _FakeResponse(s.encode())

    mock_urlopen.side_effect = fake_open
    urls = ["https://a.test", "https://b.test", "https://c.test"]
    out = descargar_paralelo(urls, max_workers=2)
    assert isinstance(out, list)
    assert len(out) == 3
    by_url = {u: s for u, s in out}
    for u in urls:
        assert by_url[u] == len(u.encode())


def test_descargar_paralelo_lista_vacía():
    assert descargar_paralelo([], max_workers=3) == []


# --- Tests para factorizar ---


def test_factorizar_casos_basicos():
    assert factorizar(2) == [2]
    assert factorizar(3) == [3]
    assert factorizar(4) == [2, 2]
    assert factorizar(12) == [2, 2, 3]
    assert factorizar(15) == [3, 5]


def test_factorizar_uno():
    assert factorizar(1) == []


def test_factorizar_primo_grande():
    assert factorizar(97) == [97]


def test_factorizar_compuesto():
    assert factorizar(2 * 2 * 3 * 5 * 5) == [2, 2, 3, 5, 5]


# --- Tests para factorizar_paralelo ---


def test_factorizar_paralelo_varios():
    nums = [12, 17, 30]
    res = factorizar_paralelo(nums, max_workers=2)
    assert isinstance(res, dict)
    assert set(res.keys()) == set(nums)
    assert res[12] == [2, 2, 3]
    assert res[17] == [17]
    assert res[30] == [2, 3, 5]


def test_factorizar_paralelo_lista_vacía():
    assert factorizar_paralelo([], max_workers=2) == {}


def test_factorizar_paralelo_un_solo_numero():
    assert factorizar_paralelo([49], max_workers=1) == {49: [7, 7]}


# --- Tests para ejecutar_con_timeout ---


def test_ejecutar_con_timeout_exito_y_agotamiento():
    """Exige resultado correcto en caso rápido y None solo si realmente hay espera."""

    def cuadrado(x):
        return x * x

    assert ejecutar_con_timeout(cuadrado, (9,), timeout=2.0) == 81

    def lento():
        time.sleep(2.0)

    assert ejecutar_con_timeout(lento, (), timeout=0.15) is None


def test_ejecutar_con_timeout_args_varios():
    assert ejecutar_con_timeout(pow, (3, 4), timeout=1.0) == 81


# --- Tests para ejecutar_batch_con_progreso ---


def test_ejecutar_batch_con_progreso_resultados():
    tareas = [
        (lambda x: x + 1, (1,)),
        (lambda x: x * 2, (5,)),
        (pow, (2, 3)),
    ]
    out = ejecutar_batch_con_progreso(tareas, max_workers=2)
    assert isinstance(out, list)
    assert len(out) == 3
    assert sorted(out) == [2, 8, 10]


def test_ejecutar_batch_con_progreso_vacío():
    assert ejecutar_batch_con_progreso([], max_workers=2) == []


def test_ejecutar_batch_con_progreso_una_tarea():
    assert ejecutar_batch_con_progreso([(sum, ((1, 2, 3),))], max_workers=1) == [6]


# --- Integración ligera ---


def test_integracion_factorizar_y_paralelo_coinciden():
    nums = [2, 100, 2310]
    sec = {n: factorizar(n) for n in nums}
    par = factorizar_paralelo(nums, max_workers=2)
    assert par == sec
