# Práctica 4: Tablas Hash
# Nombre: 
# Número de cuenta:

from typing import Any, Optional


def hash_function(key: str, size: int) -> int:
    """
    Hash simple: suma de ordinales de caracteres módulo tamaño.
    """
    suma_ordinales = 0

    #recorremos cada caracter en la cadena
    for caracter in key:
        #Sumar al acmulador el valor entero de cada caracter
        suma_ordinales += ord(caracter)
    
    return suma_ordinales % size


def linear_search(arr: list, target: Any) -> int:
    """Retorna el índice de target en arr o -1 si no se encuentra."""
   
    #Recorremos la lista 
   #Recorremos un un bucle el arreglo
    for i in range (len(arr)):
        if(arr[i] == target):
            print(f"Elemento encontrado {arr[i]}")
            return i
    print("Elemento no encontrado")
    return -1

lista = [1,2,3,4]
longitud = len(lista)
print (longitud)
linear_search(lista, 1)

def binary_search(arr: list, target: Any) -> int:
    """Asume que arr está ordenado. Retorna el índice de target o -1 si no se encuentra."""
    #Declaramos los índices de referencia para la búsqueda binaria
    low = 0 #low siempre al inicio del arreglo
    high = len(arr) - 1 #siempre en el último índice del arreglo
    while (low <= high):
        mid = (low + high) //2 #mid siempre en la mitad de arreglo o en el elemento anterior a la mitad si el arreglo es par

        if (arr[mid] == target):
            print(f"Elemento encontrado", arr[mid])
            return mid #Elemento ecncontrado
        elif (arr[mid] < target): #Si lo perteneciente a la mitad del arreglo es menor a lo que buscamos, dejamos de considerar lo pervio a la mitad (y a la mitad actual)
            low = mid + 1
        else: #Si lo perteneciente a la mitas del arreglo es mayor a los que buscamos, dejamos de considerar lo que estaba despés de la mitad ( y a la mitad)
            high = mid - 1

    #Si terminó while, el elemento no se encontró
    print("Elemento no encontrado")
    return -1       

lista = [0,1,2,3,4,5,6,7,8,9]
binary_search(lista, 0)


class HashTable:
    """Tabla hash con encadenamiento (lista de cubetas)."""
    def __init__(self, size :int):
        self.size = size #tamañi de la lista, el que proporcionemos
        #Creamos la tabla hash con chaining, o sea una lista llena de listas vacías (buckets)
        self.table = [[] for _ in range(self.size)]
        self.num_elementos = 0


    def hash_function(self, key:str) -> int:
        suma_ordinales = 0

        #recorremos cada caracter en la cadena
        for caracter in key:
            #Sumar al acmulador el valor entero de cada caracter
            suma_ordinales += ord(caracter)
        return suma_ordinales % self.size 
    def insert(self, key: str, value: Any) -> None:
        indice = self.hash_function(key, self.size)
        bucket = self.table[indice]

        #Revisar si la llave ya existe en la cubeta para actualizar su valor
        for i,(k,v) in enumerate(bucket):
            if key == k:
                bucket[i] = (key, value) #Actualizar la tupla
                return
        #Si el ciclo temina y no existía la llave, la agregamos en el bucket
        bucket.append((key, value))
        self.num_elementos += 1
    def search (self, key: str) -> Any:
        indice = self.hash_function(key)
        bucket = self.table[indice]
    #Buscar linealmente dentro del bucket
        for k, v in bucket:
            if key == k:
                return v
    
        return None #Si no se encontro la llave
    def delete(self, key: str) -> bool:

        indice = self.hash_function(key, self.size)
        bucket = self.table[indice]

        #Buscar la llave en bucket
        for i,(k , v) in enumerate(bucket):
            if key == k:
                del bucket[i] #Se borra la clave -> valor de la lista
                self.num_elementos -= 1 #Restamos el contador de elementos
                return True
        return False #Se termina el ciclo for, entonces no se encnotró la llave
      
    def __contains__(self, key: str) -> bool:
        #Para ver si existe la llave
        indice = self.hash_function(key, self.size)
        bucket = self.table[indice]

        for k, v in bucket:
            if key == k:
                return True
        return False

    def load_factor(self) -> float:
        #El factor de carga se calcula con el número actual de elementos entre el tamaño de la tabla
        if self.size == 0:
            return 0.0
        return self.num_elementos / self.size
    
    def resize(self, new_size: int) -> None:

        #Rehashing
        #Guardar la tabla con el tamaño viejo de forma temporal
    
        old_table = self.table

        #Le damos el tamaño nuevo a la tabla actual

        self.size = new_size
        self.table = [[] for _ in range(self.size)]
        self.num_elementos = 0 #Para volver a contar todos los elementos

        #Insertamos todo de nuevo
        #Debemos de hacer insert otra vez porque como la tabla cambió de tamaño
        #el número asociado a cada llave también cambia

        for bucket in old_table:
            for k, v in bucket:
                self.insert(k, v)

