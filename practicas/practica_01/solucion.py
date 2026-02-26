# Práctica 1: Insertion Sort
# Nombre: 
# Número de cuenta:

def insertion_sort(arr: list[int]) -> list[int]:
    """
    Ordena una lista usando Insertion Sort.
    
    Args:
        arr: Lista de enteros a ordenar
        
    Returns:
        Lista ordenada (modifica in-place y retorna la misma lista)
    """
    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1
        # Mover elementos mayores que key una posición adelante
        while j >= 0 and arr[j] > key:
            arr[j + 1] = arr[j]
            j -= 1
        arr[j + 1] = key
    return arr
    pass


def insertion_sort_desc(arr: list[int]) -> list[int]:
    """
    Ordena una lista de mayor a menor usando Insertion Sort.
    
    Args:
        arr: Lista de enteros a ordenar
        
    Returns:
        Lista ordenada de mayor a menor
    """
    # TODO: Implementar
    pass
     #Declaramos la lista vacía que contendrá los elementos ordenados
    lista_ordenada = []
    #Recorremos los elementos del arreglo desordenado
    for numero in arr:
        #Debemos de agregar el número a la nueva lista en su posición
        lista_ordenada.append(numero)
        #Creamos el índice para recorrer la lista ordenada
        j = len(lista_ordenada) - 1
        #Mientras el número de la izquierda sea mayor al insertado y además no estemos
        #en la posición 0, intercambiamos los números
        while j > 0 and lista_ordenada[j - 1] < numero:
            lista_ordenada[j] = lista_ordenada[j - 1]
            j -= 1
        #Colocamos el número en su posición
        lista_ordenada[j] = numero
    return lista_ordenada

arr = [2,5,8,12,11,13,5,6]
print("lista ordenada de mayor a menor:", insertion_sort_desc(arr))



def insertion_sort_count(arr: list[int]) -> tuple[list[int], int]:
    """
    Ordena y cuenta el número de comparaciones realizadas.
    
    Args:
        arr: Lista de enteros a ordenar
        
    Returns:
        Tupla (lista_ordenada, num_comparaciones)
    """
    # TODO: Implementar
    pass
    #Declaramos el contador de comparaciones
    comparaciones = 0
    #Declaramos la tupla que contendrá la lista ordenada y el número de comparaciones
    tupla = ([], 0)
    #Recorremos los elementos del arreglo desordenado
    for i in range(1, len(arr)):
        key = arr[i]
        j = i -1
        #Mientras el número de la izquierda sea mayor al siguiente
        #y además j esté en un indice válido, intercambiamos los números
        
        while j >= 0:
                comparaciones += 1 #Aumentamos el contador de comparaciones, aún que no se intercambien los elmentos
                if arr[j] > key:
                    arr [j + 1] = arr[j]
                    j-=1
                else:
                    break
        arr[j + 1] = key
        #Regresamos la tupla con la lista ordenada y el numero de comparaciones
    return arr, comparaciones
arr = [12, 11, 13, 5, 6]
tupla = insertion_sort_count(arr)
print(f"lista ordenada: {tupla[0]}, número de comparaciones: {tupla[1]}")