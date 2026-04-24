import pytest
import sys
from pathlib import Path
import time

# Agregar el directorio raíz al path para las importaciones
sys.path.insert(0, str(Path(__file__).parent.parent.parent.parent))

from practicas.practica_10.solucion import (
    es_primo,
    encontrar_primos_secuencial,
    encontrar_primos_paralelo,
    procesar_rango,
    calcular_paralelo,
    comparar_rendimiento,
)


# --- Tests para es_primo ---

def test_es_primo_casos_basicos():
    """Prueba casos básicos de números primos."""
    assert es_primo(2) == True
    assert es_primo(3) == True
    assert es_primo(5) == True
    assert es_primo(7) == True
    assert es_primo(11) == True
    assert es_primo(13) == True


def test_es_primo_no_primos():
    """Prueba casos de números que no son primos."""
    assert es_primo(1) == False
    assert es_primo(4) == False
    assert es_primo(6) == False
    assert es_primo(8) == False
    assert es_primo(9) == False
    assert es_primo(10) == False


def test_es_primo_grandes():
    """Prueba con números más grandes."""
    assert es_primo(97) == True
    assert es_primo(100) == False
    assert es_primo(101) == True
    assert es_primo(121) == False


# --- Tests para encontrar_primos_secuencial ---

def test_encontrar_primos_secuencial_pequeno():
    """Prueba con rango pequeño."""
    primos = encontrar_primos_secuencial(10)
    assert primos == [2, 3, 5, 7]


def test_encontrar_primos_secuencial_100():
    """Prueba con límite 100."""
    primos = encontrar_primos_secuencial(100)
    assert len(primos) == 25
    assert primos[0] == 2
    assert primos[-1] == 97


def test_encontrar_primos_secuencial_1000():
    """Prueba con límite 1000."""
    primos = encontrar_primos_secuencial(1000)
    assert len(primos) == 168
    assert 2 in primos
    assert 997 in primos


def test_encontrar_primos_secuencial_vacio():
    """Prueba con límite menor a 2."""
    primos = encontrar_primos_secuencial(1)
    assert primos == []


def test_encontrar_primos_secuencial_solo_dos():
    """Prueba con límite 2."""
    primos = encontrar_primos_secuencial(2)
    assert primos == [2]


# --- Tests para encontrar_primos_paralelo ---

def test_encontrar_primos_paralelo_pequeno():
    """Prueba versión paralela con rango pequeño."""
    primos = encontrar_primos_paralelo(10, 2)
    assert sorted(primos) == [2, 3, 5, 7]


def test_encontrar_primos_paralelo_100():
    """Prueba versión paralela con límite 100."""
    primos = encontrar_primos_paralelo(100, 4)
    assert len(primos) == 25
    assert 2 in primos
    assert 97 in primos


def test_encontrar_primos_paralelo_1000():
    """Prueba versión paralela con límite 1000."""
    primos = encontrar_primos_paralelo(1000, 4)
    assert len(primos) == 168


def test_encontrar_primos_paralelo_vs_secuencial():
    """Verifica que paralelo y secuencial dan el mismo resultado."""
    primos_sec = encontrar_primos_secuencial(500)
    primos_par = encontrar_primos_paralelo(500, 4)
    
    assert sorted(primos_sec) == sorted(primos_par)
    assert len(primos_sec) == len(primos_par)


# --- Tests para procesar_rango ---

def test_procesar_rango_suma():
    """Prueba suma en un rango."""
    # suma de 1 a 5 = 15
    resultado = procesar_rango(1, 5, 'suma')
    assert resultado == 15


def test_procesar_rango_suma_cuadrados():
    """Prueba suma de cuadrados."""
    # 1^2 + 2^2 + 3^2 = 14
    resultado = procesar_rango(1, 3, 'suma_cuadrados')
    assert resultado == 14


def test_procesar_rango_producto():
    """Prueba producto en un rango."""
    # 1 * 2 * 3 * 4 = 24
    resultado = procesar_rango(1, 4, 'producto')
    assert resultado == 24


def test_procesar_rango_suma_largo():
    """Prueba suma con rango más largo."""
    # suma de 1 a 100 = 5050
    resultado = procesar_rango(1, 100, 'suma')
    assert resultado == 5050


# --- Tests para calcular_paralelo ---

def test_calcular_paralelo_suma():
    """Prueba suma paralela."""
    # suma de 1 a 10 = 55
    resultado = calcular_paralelo(10, 'suma', 2)
    assert resultado == 55


def test_calcular_paralelo_suma_cuadrados():
    """Prueba suma de cuadrados paralela."""
    # 1^2 + 2^2 + ... + 5^2 = 55
    resultado = calcular_paralelo(5, 'suma_cuadrados', 2)
    assert resultado == 55


def test_calcular_paralelo_producto():
    """Prueba producto paralelo."""
    # 1 * 2 * 3 * 4 * 5 = 120
    resultado = calcular_paralelo(5, 'producto', 2)
    assert resultado == 120


def test_calcular_paralelo_vs_secuencial_suma():
    """Verifica que paralelo da el mismo resultado que secuencial."""
    n = 100
    resultado_sec = procesar_rango(1, n, 'suma')
    resultado_par = calcular_paralelo(n, 'suma', 4)
    
    assert resultado_sec == resultado_par


def test_calcular_paralelo_vs_secuencial_producto():
    """Verifica que paralelo da el mismo resultado para producto."""
    n = 10
    resultado_sec = procesar_rango(1, n, 'producto')
    resultado_par = calcular_paralelo(n, 'producto', 4)
    
    assert resultado_sec == resultado_par


def test_calcular_paralelo_diferentes_procesos():
    """Prueba con diferentes números de procesos."""
    n = 50
    resultado_1 = calcular_paralelo(n, 'suma', 1)
    resultado_2 = calcular_paralelo(n, 'suma', 2)
    resultado_4 = calcular_paralelo(n, 'suma', 4)
    
    assert resultado_1 == resultado_2 == resultado_4


# --- Tests para comparar_rendimiento ---

def test_comparar_rendimiento_estructura():
    """Verifica que comparar_rendimiento retorna la estructura correcta."""
    resultado = comparar_rendimiento(1000)
    
    assert isinstance(resultado, dict)
    assert 'tiempo_secuencial' in resultado
    assert 'tiempo_paralelo' in resultado
    assert 'speedup' in resultado
    assert 'num_primos' in resultado


def test_comparar_rendimiento_valores():
    """Verifica que los valores sean razonables."""
    resultado = comparar_rendimiento(1000)
    
    assert resultado['tiempo_secuencial'] > 0
    assert resultado['tiempo_paralelo'] > 0
    assert resultado['num_primos'] == 168  # Primos hasta 1000
    assert resultado['speedup'] > 0


def test_comparar_rendimiento_consistencia():
    """Verifica consistencia en múltiples llamadas."""
    resultado1 = comparar_rendimiento(500)
    resultado2 = comparar_rendimiento(500)
    
    # Mismo número de primos
    assert resultado1['num_primos'] == resultado2['num_primos']


# --- Tests de integración ---

def test_integracion_pequeno():
    """Test de integración con números pequeños."""
    limite = 30
    
    primos_sec = encontrar_primos_secuencial(limite)
    primos_par = encontrar_primos_paralelo(limite, 2)
    
    assert sorted(primos_sec) == sorted(primos_par)
    assert all(es_primo(p) for p in primos_sec)


def test_integracion_mediano():
    """Test de integración con números medianos."""
    limite = 500
    
    primos_sec = encontrar_primos_secuencial(limite)
    primos_par = encontrar_primos_paralelo(limite, 4)
    
    assert sorted(primos_sec) == sorted(primos_par)
    assert len(primos_sec) > 0


@pytest.mark.slow
def test_integracion_grande():
    """Test de integración con números grandes (puede ser lento)."""
    limite = 10000
    
    primos_sec = encontrar_primos_secuencial(limite)
    primos_par = encontrar_primos_paralelo(limite, 4)
    
    assert sorted(primos_sec) == sorted(primos_par)
    assert len(primos_sec) == 1229  # Cantidad de primos hasta 10000
