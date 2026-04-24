# Práctica 9: Ordenamiento Externo
# Nombre: 
# Número de cuenta:

import os
import heapq
import shutil
import tempfile
from typing import Iterator


def dividir_archivo(archivo: str, chunk_size: int, 
                    directorio_temp: str) -> list[str]:
    """
    Divide un archivo en chunks, ordena cada uno y los guarda.
    
    Args:
        archivo: Ruta al archivo a dividir (un número por línea)
        chunk_size: Cantidad de números por chunk
        directorio_temp: Directorio para archivos temporales
        
    Returns:
        Lista de rutas a los archivos temporales ordenados
    """
    # TODO: Implementar
    #Hacemos el directorio temporal si no existe
    if not os.path.exists(directorio_temp):
        os.makedirs(directorio_temp)

    rutas_temp = []
    chunk = []
    contador_chunks = 1

    #Leer el archivo línea por línea 
    with open(archivo, 'r') as f:
        for linea in f:
            linea = linea.strip()
            if not linea:
              continue
            chunk.append(int(linea))     

            if len(chunk) >= chunk_size:
                chunk.sort()
                
                nombre_archivo = f"chunk_{contador_chunks}.txt"
                ruta_chunk = os.path.join(directorio_temp, nombre_archivo)
                with open(ruta_chunk, 'w') as f_out:
                    for num in chunk:
                        f_out.write(f"{num}\n")
                rutas_temp.append(ruta_chunk)
                contador_chunks += 1
                chunk = []  
        if chunk:
            chunk.sort()
            nombre_archivo = f"chunk_{contador_chunks}.txt"
            ruta_chunk = os.path.join(directorio_temp, nombre_archivo)
            with open(ruta_chunk, 'w') as f_out:
                for num in chunk:
                    f_out.write(f"{num}\n")
            rutas_temp.append(ruta_chunk)
    return rutas_temp
def merge_archivos(archivos: list[str], salida: str) -> None:
    """
    Fusiona múltiples archivos ordenados en uno solo.
    Usa heapq.merge para eficiencia.
    
    Args:
        archivos: Lista de rutas a archivos ordenados
        salida: Ruta al archivo de salida
    """
    # TODO: Implementar
    apuntadores_archivos = [open(ruta, 'r') for ruta in archivos]
    
    try:
        with open(salida, 'w') as f_out:
            min_heap = []
            
            #Inicialización: Leemos la primera línea de cada archivo chunk
            for index, f_ptr in enumerate(apuntadores_archivos):
                linea = f_ptr.readline()
                if linea:
                   
                    heapq.heappush(min_heap, (int(linea.strip()), index))
                    
    
            while min_heap:
                
                valor_minimo, file_index = heapq.heappop(min_heap)
                
                # Lo escribimos directamente al archivo final
                f_out.write(f"{valor_minimo}\n")
                
          
                siguiente_linea = apuntadores_archivos[file_index].readline()
                
             
                if siguiente_linea:
                    heapq.heappush(min_heap, (int(siguiente_linea.strip()), file_index))
                    
    finally:
   
        for f_ptr in apuntadores_archivos:
            f_ptr.close()


def external_merge_sort(archivo: str, salida: str, 
                        memoria_mb: int = 100) -> None:
    """
    Ordena un archivo grande usando merge sort externo.
    
    Args:
        archivo: Ruta al archivo a ordenar (un número por línea)
        salida: Ruta al archivo de salida ordenado
        memoria_mb: Memoria disponible en MB (aproximada)
    """
    # TODO: Implementar
    # Hint: Estimar chunk_size basado en memoria_mb
    # Un int en Python usa ~28 bytes, más overhead

    # Convertimos Megabytes a Bytes (1 MB = 1024 * 1024 bytes)
    bytes_totales = memoria_mb * 1024 * 1024
    bytes_por_elemento = 50 
    
    # Calculamos cuántos números podemos tener en RAM simultáneamente
    chunk_size = bytes_totales // bytes_por_elemento
    
    print(f"Configuración: Límite de {memoria_mb} MB")
    print(f"-> Procesando en bloques de {chunk_size} números.")
    
    directorio_temp = "temp_chunks_dir"
    
    try:
     
        # (Llamar a la función del Ejercicio 1)
        rutas_temporales = dividir_archivo(archivo, chunk_size, directorio_temp)
        
      
        merge_archivos(rutas_temporales, salida)
        
    finally:
       
        if os.path.exists(directorio_temp):
            shutil.rmtree(directorio_temp)
            print("Limpieza de archivos temporales completada.")


def generar_archivo_prueba(archivo: str, n: int) -> None:
    """
    Genera un archivo de prueba con n números aleatorios.
    Útil para probar tu implementación.
    
    Args:
        archivo: Ruta al archivo a crear
        n: Cantidad de números a generar
    """
    import random
    with open(archivo, 'w') as f:
        for _ in range(n):
            f.write(f"{random.randint(0, 1_000_000)}\n")


def verificar_ordenado(archivo: str) -> bool:
    """
    Verifica que un archivo esté ordenado.
    
    Args:
        archivo: Ruta al archivo a verificar
        
    Returns:
        True si está ordenado, False si no
    """
    with open(archivo, 'r') as f:
        prev = float('-inf')
        for linea in f:
            num = int(linea.strip())
            if num < prev:
                return False
            prev = num
    return True
