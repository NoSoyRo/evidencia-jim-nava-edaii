import pytest
from pathlib import Path
import csv
import json
import sys
from pathlib import Path

# Agregar el directorio raíz al path para las importaciones
sys.path.insert(0, str(Path(__file__).parent.parent.parent.parent))

# Importar las funciones de la solución del estudiante
from practicas.practica_08.solucion import (
    contar_lineas,
    contar_palabras,
    buscar_en_archivo,
    leer_csv,
    escribir_csv,
    filtrar_csv,
    leer_json,
    escribir_json,
    merge_json,
)

# --- Fixtures para crear archivos temporales ---

@pytest.fixture
def archivo_texto(tmp_path: Path) -> Path:
    """Crea un archivo de texto temporal para las pruebas."""
    contenido = "Hola mundo\nEsta es una prueba\nAdios mundo\n"
    archivo = tmp_path / "test.txt"
    archivo.write_text(contenido)
    return archivo

@pytest.fixture
def archivo_csv(tmp_path: Path) -> Path:
    """Crea un archivo CSV temporal para las pruebas."""
    archivo = tmp_path / "test.csv"
    datos = [
        {'nombre': 'Ana', 'edad': '28', 'ciudad': 'Madrid'},
        {'nombre': 'Luis', 'edad': '32', 'ciudad': 'Barcelona'},
        {'nombre': 'Ana', 'edad': '25', 'ciudad': 'Sevilla'}
    ]
    with open(archivo, 'w', newline='') as f:
        writer = csv.DictWriter(f, fieldnames=datos[0].keys())
        writer.writeheader()
        writer.writerows(datos)
    return archivo

@pytest.fixture
def archivos_json(tmp_path: Path) -> list[Path]:
    """Crea múltiples archivos JSON temporales para pruebas de merge."""
    json1 = tmp_path / "j1.json"
    json2 = tmp_path / "j2.json"
    json1.write_text(json.dumps({"a": 1, "b": 2}))
    json2.write_text(json.dumps({"c": 3, "d": 4}))
    return [json1, json2]

# --- Tests para Archivos de Texto ---

def test_contar_lineas(archivo_texto: Path):
    assert contar_lineas(str(archivo_texto)) == 3

def test_contar_palabras(archivo_texto: Path):
    assert contar_palabras(str(archivo_texto)) == 7

def test_buscar_en_archivo(archivo_texto: Path):
    assert buscar_en_archivo(str(archivo_texto), "mundo") == [1, 3]
    assert buscar_en_archivo(str(archivo_texto), "no_existe") == []

# --- Tests para Archivos CSV ---

def test_leer_csv(archivo_csv: Path):
    datos = leer_csv(str(archivo_csv))
    assert len(datos) == 3
    assert datos[0] == {'nombre': 'Ana', 'edad': '28', 'ciudad': 'Madrid'}
    assert datos[1]['nombre'] == 'Luis'

def test_escribir_csv(tmp_path: Path):
    archivo_salida = tmp_path / "salida.csv"
    datos_a_escribir = [
        {'id': '1', 'valor': 'A'},
        {'id': '2', 'valor': 'B'}
    ]
    escribir_csv(str(archivo_salida), datos_a_escribir)
    
    with open(archivo_salida, 'r') as f:
        reader = csv.reader(f)
        contenido = list(reader)
        
    assert contenido[0] == ['id', 'valor']
    assert contenido[1] == ['1', 'A']

def test_filtrar_csv(archivo_csv: Path, tmp_path: Path):
    archivo_salida = tmp_path / "filtrado.csv"
    num_filas = filtrar_csv(str(archivo_csv), str(archivo_salida), "nombre", "Ana")
    
    assert num_filas == 2
    
    datos_filtrados = leer_csv(str(archivo_salida))
    assert len(datos_filtrados) == 2
    assert datos_filtrados[0]['ciudad'] == 'Madrid'
    assert datos_filtrados[1]['ciudad'] == 'Sevilla'

# --- Tests para Archivos JSON ---

def test_leer_escribir_json(tmp_path: Path):
    archivo = tmp_path / "test.json"
    datos_originales = {"clave": "valor", "numeros": [1, 2, 3]}
    
    escribir_json(str(archivo), datos_originales)
    datos_leidos = leer_json(str(archivo))
    
    assert datos_leidos == datos_originales

def test_merge_json(archivos_json: list[Path], tmp_path: Path):
    archivo_salida = tmp_path / "merged.json"
    merge_json([str(p) for p in archivos_json], str(archivo_salida))
    
    datos_merged = leer_json(str(archivo_salida))
    
    assert datos_merged == {"a": 1, "b": 2, "c": 3, "d": 4}

def test_merge_json_un_archivo(tmp_path: Path):
    archivo_salida = tmp_path / "merged_uno.json"
    json_uno = tmp_path / "uno.json"
    json_uno.write_text('{"uno": 1}')

    merge_json([str(json_uno)], str(archivo_salida))
    datos_merged = leer_json(str(archivo_salida))
    assert datos_merged == {"uno": 1}
