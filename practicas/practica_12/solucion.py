# Práctica 12: Patrón Map-Reduce
# Nombre: 
# Número de cuenta:

from multiprocessing import Pool
from collections import defaultdict
from typing import Callable
import re


def _map_documento_indice(par: tuple[str, str]) -> list[tuple[str, str]]:
    nombre_doc, contenido = par
    palabras_unicas = set(token for token, _ in map_function(contenido))
    return [(palabra, nombre_doc) for palabra in palabras_unicas]


# ============== MAP-REDUCE BÁSICO ==============

def map_function(documento: str) -> list[tuple[str, int]]:
    """
    Fase Map para contar palabras.
    
    Args:
        documento: Texto a procesar
        
    Returns:
        Lista de tuplas (palabra, 1)
    """
    tokens = re.findall(r"\w+", documento.lower())
    return [(token, 1) for token in tokens]


def reduce_function(pares: list[tuple[str, int]]) -> dict[str, int]:
    """
    Fase Reduce: agrupa por clave y suma valores.
    
    Args:
        pares: Lista de (palabra, conteo)
        
    Returns:
        Diccionario {palabra: conteo_total}
    """
    acumulado: defaultdict[str, int] = defaultdict(int)
    for palabra, conteo in pares:
        acumulado[palabra] += conteo
    return dict(acumulado)


def map_reduce(documentos: list[str], num_workers: int = 4) -> dict[str, int]:
    """
    Implementación completa de Map-Reduce para contar palabras.
    
    Args:
        documentos: Lista de documentos (strings)
        num_workers: Número de procesos paralelos
        
    Returns:
        Diccionario {palabra: conteo_total}
    """
    if not documentos:
        return {}

    with Pool(processes=num_workers) as pool:
        pares_por_documento = pool.map(map_function, documentos)

    pares = [par for grupo in pares_por_documento for par in grupo]
    return reduce_function(pares)


# ============== ANÁLISIS DE LOGS ==============

def map_logs(linea: str) -> tuple[str, dict]:
    """
    Parsea una línea de log Apache.
    Formato: IP - - [fecha] "método url" código bytes
    
    Args:
        linea: Línea del archivo de log
        
    Returns:
        Tupla (ip, {requests: 1, bytes: n})
    """
    partes = linea.strip().split()
    if not partes:
        raise ValueError("La línea de log está vacía")

    ip = partes[0]
    bytes_transferidos = int(partes[-1])
    return ip, {"requests": 1, "bytes": bytes_transferidos}


def reduce_logs(datos: list[tuple[str, dict]]) -> dict[str, dict]:
    """
    Agrupa estadísticas por IP.
    
    Args:
        datos: Lista de (ip, stats)
        
    Returns:
        {ip: {total_requests, total_bytes}}
    """
    acumulado: dict[str, dict[str, int]] = defaultdict(lambda: {"total_requests": 0, "total_bytes": 0})

    for ip, stats in datos:
        acumulado[ip]["total_requests"] += stats.get("requests", 0)
        acumulado[ip]["total_bytes"] += stats.get("bytes", 0)

    return dict(acumulado)


def analizar_logs(archivo_log: str, num_workers: int = 4) -> dict:
    """
    Analiza un archivo de logs usando Map-Reduce.
    
    Args:
        archivo_log: Ruta al archivo de logs
        num_workers: Número de procesos
        
    Returns:
        Estadísticas por IP
    """
    with open(archivo_log, "r", encoding="utf-8") as archivo:
        lineas = [linea.strip() for linea in archivo if linea.strip()]

    if not lineas:
        return {}

    with Pool(processes=num_workers) as pool:
        datos = pool.map(map_logs, lineas)

    return reduce_logs(datos)


# ============== ÍNDICE INVERTIDO ==============

def crear_indice_invertido(documentos: dict[str, str], 
                           num_workers: int = 4) -> dict[str, list[str]]:
    """
    Crea un índice invertido usando Map-Reduce.
    
    Args:
        documentos: {nombre_doc: contenido}
        num_workers: Número de procesos
        
    Returns:
        {palabra: [docs donde aparece]}
    """
    if not documentos:
        return {}

    items = list(documentos.items())

    with Pool(processes=num_workers) as pool:
        pares_por_documento = pool.map(_map_documento_indice, items)

    indice: defaultdict[str, set[str]] = defaultdict(set)
    for pares in pares_por_documento:
        for palabra, nombre_doc in pares:
            indice[palabra].add(nombre_doc)

    return {palabra: sorted(documentos_asociados) for palabra, documentos_asociados in indice.items()}


def buscar_en_indice(indice: dict[str, list[str]], query: str) -> list[str]:
    """
    Busca documentos que contengan todas las palabras del query.
    
    Args:
        indice: Índice invertido
        query: Palabras a buscar separadas por espacios
        
    Returns:
        Lista de documentos que contienen todas las palabras
    """
    palabras = re.findall(r"\w+", query.lower())
    if not palabras:
        return []

    conjuntos = []
    for palabra in palabras:
        documentos = indice.get(palabra)
        if not documentos:
            return []
        conjuntos.append(set(documentos))

    coincidencias = set.intersection(*conjuntos)
    return sorted(coincidencias)


if __name__ == "__main__":
    # Ejemplo de conteo de palabras
    documentos = [
        "el gato negro y el perro blanco",
        "el perro juega con el gato",
        "el gato duerme todo el dia"
    ]
    
    resultado = map_reduce(documentos)
    print("Conteo de palabras:")
    for palabra, conteo in sorted(resultado.items(), key=lambda x: -x[1]):
        print(f"  {palabra}: {conteo}")
