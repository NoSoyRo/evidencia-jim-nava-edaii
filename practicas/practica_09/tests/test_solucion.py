import pytest
import os
import sys
import tempfile
from pathlib import Path
import heapq

# Agregar el directorio raíz al path para las importaciones
sys.path.insert(0, str(Path(__file__).parent.parent.parent.parent))

from practicas.practica_09.solucion import (
    dividir_archivo,
    merge_archivos,
    external_merge_sort,
)


@pytest.fixture
def directorio_temp():
    """Crea un directorio temporal para las pruebas."""
    with tempfile.TemporaryDirectory() as tmpdir:
        yield tmpdir


@pytest.fixture
def archivo_numeros(directorio_temp):
    """Crea un archivo con números desordenados."""
    archivo = os.path.join(directorio_temp, "numeros.txt")
    numeros = [64, 34, 25, 12, 22, 11, 90, 88, 45, 50, 32, 12, 5, 99, 1]
    with open(archivo, 'w') as f:
        for num in numeros:
            f.write(f"{num}\n")
    return archivo


@pytest.fixture
def archivo_grande(directorio_temp):
    """Crea un archivo con muchos números desordenados."""
    archivo = os.path.join(directorio_temp, "numeros_grandes.txt")
    with open(archivo, 'w') as f:
        # Generar 1000 números aleatorios
        import random
        numeros = [random.randint(1, 10000) for _ in range(1000)]
        for num in numeros:
            f.write(f"{num}\n")
    return archivo


# --- Tests para Ejercicio 1: Dividir archivo ---

def test_dividir_archivo_basico(archivo_numeros, directorio_temp):
    """Prueba la división básica de un archivo."""
    chunk_size = 5
    directorio_chunks = os.path.join(directorio_temp, "chunks")
    os.makedirs(directorio_chunks, exist_ok=True)
    
    archivos_chunks = dividir_archivo(archivo_numeros, chunk_size, directorio_chunks)
    
    # Verificar que se crearon archivos
    assert len(archivos_chunks) > 0
    
    # Verificar que cada archivo existe
    for archivo in archivos_chunks:
        assert os.path.exists(archivo)


def test_dividir_archivo_chunks_ordenados(archivo_numeros, directorio_temp):
    """Verifica que cada chunk esté ordenado."""
    chunk_size = 5
    directorio_chunks = os.path.join(directorio_temp, "chunks")
    os.makedirs(directorio_chunks, exist_ok=True)
    
    archivos_chunks = dividir_archivo(archivo_numeros, chunk_size, directorio_chunks)
    
    # Verificar que cada chunk tiene números ordenados
    for archivo in archivos_chunks:
        with open(archivo, 'r') as f:
            numeros = [int(line.strip()) for line in f if line.strip()]
            assert numeros == sorted(numeros), f"Chunk {archivo} no está ordenado"


def test_dividir_archivo_tamano_chunks(archivo_numeros, directorio_temp):
    """Verifica que los chunks tengan el tamaño esperado."""
    chunk_size = 5
    directorio_chunks = os.path.join(directorio_temp, "chunks")
    os.makedirs(directorio_chunks, exist_ok=True)
    
    archivos_chunks = dividir_archivo(archivo_numeros, chunk_size, directorio_chunks)
    
    # Contar líneas en cada chunk (excepto posiblemente el último)
    for i, archivo in enumerate(archivos_chunks[:-1]):
        with open(archivo, 'r') as f:
            lineas = [line for line in f if line.strip()]
            assert len(lineas) == chunk_size, f"Chunk {i} tiene {len(lineas)} líneas, esperadas {chunk_size}"


def test_dividir_archivo_preserva_datos(archivo_numeros, directorio_temp):
    """Verifica que se preservan todos los datos después de dividir."""
    chunk_size = 3
    directorio_chunks = os.path.join(directorio_temp, "chunks")
    os.makedirs(directorio_chunks, exist_ok=True)
    
    # Leer números originales
    with open(archivo_numeros, 'r') as f:
        numeros_originales = sorted([int(line.strip()) for line in f if line.strip()])
    
    # Dividir y recolectar
    archivos_chunks = dividir_archivo(archivo_numeros, chunk_size, directorio_chunks)
    numeros_recolectados = []
    
    for archivo in archivos_chunks:
        with open(archivo, 'r') as f:
            numeros_recolectados.extend([int(line.strip()) for line in f if line.strip()])
    
    assert sorted(numeros_recolectados) == numeros_originales


# --- Tests para Ejercicio 2: Fusión de archivos ---

def test_merge_archivos_basico(directorio_temp):
    """Prueba la fusión básica de dos archivos ordenados."""
    # Crear dos archivos ordenados
    archivo1 = os.path.join(directorio_temp, "archivo1.txt")
    archivo2 = os.path.join(directorio_temp, "archivo2.txt")
    
    with open(archivo1, 'w') as f:
        for num in [1, 3, 5, 7]:
            f.write(f"{num}\n")
    
    with open(archivo2, 'w') as f:
        for num in [2, 4, 6, 8]:
            f.write(f"{num}\n")
    
    # Fusionar
    salida = os.path.join(directorio_temp, "fusionado.txt")
    merge_archivos([archivo1, archivo2], salida)
    
    # Verificar resultado
    assert os.path.exists(salida)
    with open(salida, 'r') as f:
        numeros = [int(line.strip()) for line in f if line.strip()]
    
    assert numeros == sorted(numeros)
    assert numeros == [1, 2, 3, 4, 5, 6, 7, 8]


def test_merge_archivos_un_archivo(directorio_temp):
    """Prueba la fusión con un solo archivo."""
    archivo = os.path.join(directorio_temp, "archivo.txt")
    with open(archivo, 'w') as f:
        for num in [5, 2, 8, 1]:
            f.write(f"{num}\n")
    
    salida = os.path.join(directorio_temp, "resultado.txt")
    merge_archivos([archivo], salida)
    
    with open(salida, 'r') as f:
        numeros = [int(line.strip()) for line in f if line.strip()]
    
    assert numeros == [1, 2, 5, 8]


def test_merge_archivos_multiples(directorio_temp):
    """Prueba la fusión de múltiples archivos ordenados."""
    archivos = []
    for i in range(4):
        archivo = os.path.join(directorio_temp, f"archivo{i}.txt")
        numeros = list(range(i * 5, (i + 1) * 5))
        with open(archivo, 'w') as f:
            for num in numeros:
                f.write(f"{num}\n")
        archivos.append(archivo)
    
    salida = os.path.join(directorio_temp, "fusionado.txt")
    merge_archivos(archivos, salida)
    
    with open(salida, 'r') as f:
        numeros = [int(line.strip()) for line in f if line.strip()]
    
    assert numeros == list(range(20))


def test_merge_archivos_con_duplicados(directorio_temp):
    """Prueba la fusión con números duplicados."""
    archivo1 = os.path.join(directorio_temp, "archivo1.txt")
    archivo2 = os.path.join(directorio_temp, "archivo2.txt")
    
    with open(archivo1, 'w') as f:
        for num in [1, 3, 3, 5]:
            f.write(f"{num}\n")
    
    with open(archivo2, 'w') as f:
        for num in [2, 3, 4, 5]:
            f.write(f"{num}\n")
    
    salida = os.path.join(directorio_temp, "fusionado.txt")
    merge_archivos([archivo1, archivo2], salida)
    
    with open(salida, 'r') as f:
        numeros = [int(line.strip()) for line in f if line.strip()]
    
    assert numeros == sorted(numeros)
    assert numeros == [1, 2, 3, 3, 3, 4, 5, 5]


# --- Tests para Ejercicio 3: Ordenamiento externo completo ---

def test_external_merge_sort_basico(archivo_numeros, directorio_temp):
    """Prueba el ordenamiento externo básico."""
    salida = os.path.join(directorio_temp, "ordenado.txt")
    memoria_mb = 1  # 1 MB para forzar chunks
    
    external_merge_sort(archivo_numeros, salida, memoria_mb)
    
    assert os.path.exists(salida)
    
    with open(salida, 'r') as f:
        numeros = [int(line.strip()) for line in f if line.strip()]
    
    assert numeros == sorted(numeros)


def test_external_merge_sort_archivo_grande(archivo_grande, directorio_temp):
    """Prueba con un archivo más grande."""
    salida = os.path.join(directorio_temp, "ordenado_grande.txt")
    memoria_mb = 2
    
    external_merge_sort(archivo_grande, salida, memoria_mb)
    
    with open(salida, 'r') as f:
        numeros = [int(line.strip()) for line in f if line.strip()]
    
    assert numeros == sorted(numeros)
    assert len(numeros) == 1000


def test_external_merge_sort_preserva_cantidad(archivo_numeros, directorio_temp):
    """Verifica que se preserva la cantidad de números."""
    # Contar números originales
    with open(archivo_numeros, 'r') as f:
        cantidad_original = len([line for line in f if line.strip()])
    
    salida = os.path.join(directorio_temp, "ordenado.txt")
    external_merge_sort(archivo_numeros, salida, 1)
    
    with open(salida, 'r') as f:
        cantidad_final = len([line for line in f if line.strip()])
    
    assert cantidad_final == cantidad_original


def test_external_merge_sort_memoria_grande(archivo_numeros, directorio_temp):
    """Prueba con memoria disponible grande (sin chunking)."""
    salida = os.path.join(directorio_temp, "ordenado.txt")
    memoria_mb = 1000  # Memoria grande
    
    external_merge_sort(archivo_numeros, salida, memoria_mb)
    
    with open(salida, 'r') as f:
        numeros = [int(line.strip()) for line in f if line.strip()]
    
    assert numeros == sorted(numeros)
