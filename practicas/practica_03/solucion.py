# Práctica 3: Heap Sort y Ordenamiento Lineal
# Nombre: 
# Número de cuenta:

def heapify(arr: list[int], n: int, i: int) -> None:
    """
    Convierte un subárbol con raíz en índice i en max-heap.
    
    Args:
        arr: Lista a modificar
        n: Tamaño del heap
        i: Índice de la raíz del subárbol
    """
    # TODO: Implementar
    pass
    hijo_izq = 2 * i + 1
    hijo_der = 2 * i + 2
    if hijo_izq < n and arr[hijo_izq] > arr[i]:
        mayor = hijo_izq
    else:
        mayor = i
    if hijo_der < n and arr[hijo_der] > arr[mayor]:
        mayor = hijo_der
    if mayor != i:
        arr[i], arr[mayor] = arr[mayor], arr[i]
        heapify(arr, n, mayor)



def heap_sort(arr: list[int]) -> list[int]:
    """
    Ordena una lista usando Heap Sort.
    
    Args:
        arr: Lista a ordenar
        
    Returns:
        Lista ordenada
    """
    # TODO: Implementar
    pass
    n = len(arr) #Construimos el tamaño del heap

    for i in range(n // 2 - 1, -1, -1):
    
        heapify(arr, n, i)

    for i in range(n - 1, 0, -1):
        arr[0], arr[i] = arr[i], arr[0]
    
    heapify(arr, i, 0)
    return arr
lista_heap = [12, 11, 13, 5, 6, 7]
print("Lista original:", lista_heap)
print("Heap Sort:", heap_sort(lista_heap))


def counting_sort(arr: list[int]) -> list[int]:
    """
    Ordena usando Counting Sort.
    Asume valores enteros no negativos.
    
    Args:
        arr: Lista de enteros no negativos
        
    Returns:
        Lista ordenada
    """
    # TODO: Implementar
    pass
    # Verificar si la lista está vacía
    if not arr:
        return arr
    #Guardamos la longitud n de la lista y k para el valor máximo de el Arreglo C
    n = len(arr)
    k = max(arr) 

    #Creamos el arreglo C[0...k]
    C = [0] * (k + 1) #k + 1 porque el índice va de 0 a k
    
    #Inicializamos C en 0
    for i in range(k + 1):
        C[i] = 0
    
    for j in range(n):
        C[arr[j]] += 1

    #Hacemos la suma acumulada en el arreglo C
    for i in range(1, k + 1):
        C[i] += C[i - 1]
    #Construimos el arreglo de salida B
    B = [0] * n

    #Recorremos el arreglo de entrada de deracha a izquierda y colocamos los elementos
    #en su posición correcta en el arreglo de salida B
    for j in range(n-1, -1, -1):
        B[C[arr[j]] - 1] = arr[j]
        C[arr[j]] -= 1
    return B

lista_counting = [4, 2, 2, 8, 3, 3, 1]
print("Lista original:", lista_counting)
print("Counting Sort:", counting_sort(lista_counting))

lista_radix = [170, 45, 75, 90, 802, 24, 2, 66]
print("Lista original:", lista_radix)
print("Radix Sort:", radix_sort(lista_radix))


def radix_sort(arr: list[int]) -> list[int]:
    """
    Ordena usando Radix Sort (LSD - Least Significant Digit).
    Asume valores enteros no negativos.
    
    Args:
        arr: Lista de enteros no negativos
        
    Returns:
        Lista ordenada
    """
    if not arr:
        return arr
    
    # Encontrar el número máximo para determinar el número de dígitos
    max_num = max(arr)
    exp = 1
    
    while max_num // exp > 0:
        counting_sort_radix(arr, exp)
        exp *= 10
    
    return arr

def counting_sort_radix(arr: list[int], exp: int) -> None:
    """
    Función auxiliar para Radix Sort: ordena por un dígito específico.
    """
    n = len(arr)
    output = [0] * n
    count = [0] * 10
    
    # Contar ocurrencias del dígito
    for i in range(n):
        index = (arr[i] // exp) % 10
        count[index] += 1
    
    # Suma acumulativa
    for i in range(1, 10):
        count[i] += count[i - 1]
    
    # Construir arreglo de salida
    i = n - 1
    while i >= 0:
        index = (arr[i] // exp) % 10
        output[count[index] - 1] = arr[i]
        count[index] -= 1
        i -= 1
    
    # Copiar de vuelta al arreglo original
    for i in range(n):
        arr[i] = output[i]

# 1.- ¿Por qué Counting Sort tiene complejidad de O(n+k)?
# Porque como el arreglo contador (su extensión) depende del número más grande k más una unidad
# (por los índices de los lenguajes de programación), donde para inicializar este arreglo contador
# en ceros, necesitas k + 1 operaciones esto nos da una complejidad O(k), luego se recorre el arreglo
# de entrada para contar cuántas veces aparecen x números en dicho arreglo y registrar esas veces
# en el arreglo contador y con esto, como la extensión de este arreglo es de tamaño n, pues su complejidad
# es O(n), después nuevamente se recorre otra vez el arreglo contador para hacer una suma acumulativa
# y así poder predecir la posición de los números de la entrada y poder colocarlos en el arreglo de la
# salida (de nuevo complejidad O(k) para esta tarea del algoritmo), finalmente recorremos el arreglo
# de entrada (y de cierta forma indirecta el contador pero este solamente sirve para decirle al arreglo
# de salida donde poner los números ya ordenados) de tamaño n donde esto nos vuelve a tomar una
# complejidad de O(n). De esta forma la función complejidad queda
# T(n,k) = O(n) + O(k) + O(n) + O(k) = O(2n + 2k)  O(n+k)
# Pertenece a O(n+k) muy trivialmente porque hay una constante.
#
# 2.- ¿Cuándo es preferible usar HeapSort que QuickSort?
# En general se recomienda más usar HeapSort debido a qué le tiene una gran ventaja tanto en complejidad
# temporal como en la memoria, sin embargo si tenemos un caso donde por ejemplo escogemos el pivote
# correcto para la función partition no es "peor" usar QuickSort, de modo contrario, si tenemos precisamente
# el peor caso de QuickSort (arreglo ordenado) es totalmente mejor usar HeapSort ya que literal en cualquier
# caso tiene una complejidad de O(n log n) sin importar nada, además de que no usa memoria extra, como
# QuickSort que por las recursiones usa log (n). En mi opinión HeapSort es mucho más recomendable en muchos casos.
#
# 3.- ¿Qué ventaja tiene Radix Sort para ordenar Strings?
# Debido a que Radix Sort, no necesita comparar caracter por caracter, si no que usa las propiedades
# de los datos para poder ordenar palabras, o en este caso poder, si sabemos que cada carácter de los
# strings tiene su equivalente, en enteros (a = 1, b = 2, c=3, etc...), al recorrer de derecha a izquierda
# aprovechándose de esto, (de la equivalencia de caracteres en enteros), es muy fácil la ordenación,
# simplemente, es como si ordenamos una lista de enteros de 0 a 26 donde sabemos la posición de cada
# carácter por índice del arreglo, donde al no tener una diferencia de enteros muy grande, el algoritmo
# es de eficiencia O(d(n+k)).
    
    # Verificar si la lista está vacía
    if not arr:
        return arr
    #1 Encontrarr el número máximoo para saber cuántas veces ordenamos con radix sort
    max_num = max(arr)

    #Ordenar usando LSD
    exp = 1
    while max_num // exp > 0:
        #Debemos de usar un counting sort diferente para ordenar por los dígitos
        arr = counting_sort_digits(arr, exp)
        exp *= 10
    return arr

def counting_sort_digits(arr: list[int], exp: int) -> list[int]:
    n = len(arr) #Obtenemos la longitu de la lista de salida
    output = [0] * n #Creamos la lista de salida
    count = [0] * 10 #Creamos el arreglo de conteo para los dígitos del 0 al 9

    #Almacenamos el número de apariciones del digito actual en el indice de count
    for i in range(n):
        index = (arr[i] // exp) % 10 #Para aislar los digitos
        count[index] += 1
    
    #Hacemos las sumatoria acumulativa en count i (del 1 al 9)
    for i in range(1,10):
        count[i] += count[i - 1]
    
    #Counting Sort asegura estabililidad en Radix Sort, al recorrer de atrás hacia adelanter el input
    for i in range(n-1, -1, -1):
        index = (arr[i] // exp) % 10
        output[count[index] - 1] = arr[i]
        count[index] -= 1
    return output

lista = [170, 45, 75, 90, 802, 24, 2, 66]
print("Lista original:", lista)
print("Radix Sort:", radix_sort(lista))


#Debe de estar aquí

# 1.- ¿Por qué Counting Sort tiene complejidad de O(n+k)?
# Porque como el arreglo contador (su extensión) depende del número más grande k más una unidad
# (por los índices de los lenguajes de programación), donde para inicializar este arreglo contador
# en ceros, necesitas k + 1 operaciones esto nos da una complejidad O(k), luego se recorre el arreglo
# de entrada para contar cuántas veces aparecen x números en dicho arreglo y registrar esas veces
# en el arreglo contador y con esto, como la extensión de este arreglo es de tamaño n, pues su complejidad
# es O(n), después nuevamente se recorre otra vez el arreglo contador para hacer una suma acumulativa
# y así poder predecir la posición de los números de la entrada y poder colocarlos en el arreglo de la
# salida (de nuevo complejidad O(k) para esta tarea del algoritmo), finalmente recorremos el arreglo
# de entrada (y de cierta forma indirecta el contador pero este solamente sirve para decirle al arreglo
# de salida donde poner los números ya ordenados) de tamaño n donde esto nos vuelve a tomar una
# complejidad de O(n). De esta forma la función complejidad queda
# T(n,k) = O(n) + O(k) + O(n) + O(k) = O(2n + 2k)  O(n+k)
# Pertenece a O(n+k) muy trivialmente porque hay una constante.
#
# 2.- ¿Cuándo es preferible usar HeapSort que QuickSort?
# En general se recomienda más usar HeapSort debido a qué le tiene una gran ventaja tanto en complejidad
# temporal como en la memoria, sin embargo si tenemos un caso donde por ejemplo escogemos el pivote
# correcto para la función partition no es "peor" usar QuickSort, de modo contrario, si tenemos precisamente
# el peor caso de QuickSort (arreglo ordenado) es totalmente mejor usar HeapSort ya que literal en cualquier
# caso tiene una complejidad de O(n log n) sin importar nada, además de que no usa memoria extra, como
# QuickSort que por las recursiones usa log (n). En mi opinión HeapSort es mucho más recomendable en muchos casos.
#
# 3.- ¿Qué ventaja tiene Radix Sort para ordenar Strings?
# Debido a que Radix Sort, no necesita comparar caracter por caracter, si no que usa las propiedades
# de los datos para poder ordenar palabras, o en este caso poder, si sabemos que cada carácter de los
# strings tiene su equivalente, en enteros (a = 1, b = 2, c=3, etc...), al recorrer de derecha a izquierda
# aprovechándose de esto, (de la equivalencia de caracteres en enteros), es muy fácil la ordenación,
# simplemente, es como si ordenamos una lista de enteros de 0 a 26 donde sabemos la posición de cada
# carácter por índice del arreglo, donde al no tener una diferencia de enteros muy grande, el algoritmo
# es de eficiencia O(d(n+k)).
