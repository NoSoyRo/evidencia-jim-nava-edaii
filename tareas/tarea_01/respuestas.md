## Parte 1 Análisis Teórico.


## Respuesta 1.1
Ilustra la operación de Insertion Sort sobre el arreglo A = ⟨31, 41, 59, 26, 41, 58⟩.
Además, demuestra matemáticamente que tiene complejidad O(n²) en el peor caso.

# Análisis del Algoritmo: Insertion Sort

**Arreglo original:** `A = [31, 41, 59, 26, 41, 58]`

---

## a. Ilustración del Proceso (Trazado)

A continuación se muestra el estado del arreglo iteración por iteración. Las llaves se insertan desplazando los elementos mayores hacia la derecha para hacer un "hueco".

* **Iteración 1 (Llave = 41):**
    * Comparamos `41` con `31`. Como $41 > 31$, no hay desplazamientos.
    * *Estado actual:* `[31, 41, 59, 26, 41, 58]`

* **Iteración 2 (Llave = 59):**
    * Comparamos `59` con `41`. Como $59 > 41$, no hay desplazamientos.
    * *Estado actual:* `[31, 41, 59, 26, 41, 58]`

* **Iteración 3 (Llave = 26):**
    * Comparamos hacia atrás porque $26$ es menor.
    * $26 < 59 \rightarrow$ Desplazamos el 59: `[31, 41, 59, 59, 41, 58]`
    * $26 < 41 \rightarrow$ Desplazamos el 41: `[31, 41, 41, 59, 41, 58]`
    * $26 < 31 \rightarrow$ Desplazamos el 31: `[31, 31, 41, 59, 41, 58]`
    * Insertamos la llave (26): **`[26, 31, 41, 59, 41, 58]`**

* **Iteración 4 (Llave = 41):**
    * Comparamos hacia atrás.
    * $41 < 59 \rightarrow$ Desplazamos el 59: `[26, 31, 41, 59, 59, 58]`
    * El siguiente número es $41$. Como la condición de ser estrictamente menor ya no se cumple, nos detenemos.
    * Insertamos la llave (41): **`[26, 31, 41, 41, 59, 58]`**

* **Iteración 5 (Llave = 58):**
    * Comparamos hacia atrás.
    * $58 < 59 \rightarrow$ Desplazamos el 59: `[26, 31, 41, 41, 59, 59]`
    * $58 > 41$, nos detenemos.
    * Insertamos la llave (58): **`[26, 31, 41, 41, 58, 59]`**

> **Arreglo final ordenado:** `[26, 31, 41, 41, 58, 59]`

---

## 2. Demostración de Complejidad Asintótica Formal

Para demostrar formalmente la complejidad, utilizaremos la definición estricta de la notación Big-O ($O$), la cual es la siguiente:

Para una función dada $g(n)$, se denota al conjunto de funciones $O(g(n))$ como:

$$O(g(n)) = \{f(n): \text{existen constantes positivas } c \text{ y } n_0 \text{ tales que } 0 \le f(n) \le c \cdot g(n) \text{ para todo } n \ge n_0\}$$

En este caso, si proponemos que $g(n) = n^2$, tendríamos que primero definir la función $f(n)$ que describa el comportamiento de nuestro algoritmo Insertion Sort. 

Cuando analizamos el peor de los casos, por naturaleza, para cada iteración del ciclo si tenemos el arreglo ordenado en sentido totalmente inverso, se realizarán $n-1$ comparaciones totales. Entonces tendríamos la siguiente serie (de gauss), donde se realiza una comparación, luego dos, luego tres, y así sucesivamente hasta $n-1$:

$$f(n) = 1 + 2 + \dots + (n - 1) = \frac{n(n+1)}{2}$$

Nuestra pregunta a responder es: ¿$\frac{n(n+1)}{2} \in O(n^2)$?

### Desarrollo de la Inecuación

Al observar la definición, debemos encontrar una constante $c_1$ tal que esta función (la serie de Gauss que encontramos) sea menor o igual a una constante multiplicada por $n^2$. Proponiendo que $c_1 = 1$, tendremos que:

$$\frac{n(n+1)}{2} \le c_1n^2$$

Desarrollamos el numerador:

$$\frac{n^2 +n}{2} \le c_1n^2$$

Multiplicamos ambos lados de la inecuación por 2:

$$n^2 + n \le 2c_1n^2$$

Restamos $n^2$ de ambos lados para simplificar:

$$n \le c_1n^2$$


**Conclusión:**
La desigualdad se cumple para cualquier $n \ge 1$ (siendo $n_0 = 1$ y $c_1 = 1$). Por lo tanto, queda demostrado matemáticamente que el algoritmo Insertion Sort pertenece al conjunto de funciones de **$O(n^2)$** en su peor caso.

## Respuesta 1.2 
Usando el modelo del libro, ilustra Merge Sort sobre A = ⟨3, 41, 52, 26, 38, 57, 9, 49⟩.
Escribe la recurrencia T(n) = 2T(n/2) + O(n) y resuélvela usando el teorema maestro.

# Análisis del Algoritmo: Merge Sort

## 1. Ilustración del Modelo (Árbol de Recursión)

**Arreglo original:** `A = [3, 41, 52, 26, 38, 57, 9, 49]`

El modelo de Merge Sort consiste en una fase de "División" (Split) recursiva hasta llegar a los casos base (arreglos de tamaño 1), seguida de una fase de "Mezcla" (Merge) donde se van ordenando y combinando.

### Fase de División (Split)
* **Nivel 0:** `[3, 41, 52, 26, 38, 57, 9, 49]`
* **Nivel 1:** `[3, 41, 52, 26]` | `[38, 57, 9, 49]`
* **Nivel 2:** `[3, 41]` | `[52, 26]` | `[38, 57]` | `[9, 49]`
* **Nivel 3 (Casos Base):** `[3]` | `[41]` | `[52]` | `[26]` | `[38]` | `[57]` | `[9]` | `[49]`

### Fase de Combinación (Merge)
* **Nivel 2:** `[3, 41]` | `[26, 52]` | `[38, 57]` | `[9, 49]`
* **Nivel 1:** `[3, 26, 41, 52]` | `[9, 38, 49, 57]`
* **Nivel 0 (Arreglo final):** **`[3, 9, 26, 38, 41, 49, 52, 57]`**

---

## 2. Relación de Recurrencia y el Teorema Maestro

La recurrencia que modela el comportamiento que acabamos de ver en el árbol es:

$$T(n) = 2T(n/2) + O(n)$$

**¿Qué significa esto físicamente en un árbol que sale del Merge Sort ?**
* **$2T(n/2)$**: Significa que en cada paso, dividimos nuestro problema en **2** subproblemas, y cada uno tiene exactamente **la mitad ($n/2$)** del tamaño original.
* **$O(n)$**: Es el costo de la función `merge`. En cada nivel del árbol, tenemos que recorrer todos los elementos para combinarlos en orden. Ese recorrido nos cuesta un tiempo lineal $n$.



### Resolución por el Teorema Maestro

El Teorema Maestro nos da un otora una forma directa para resolver recurrencias de la forma:
$$T(n) = aT(n/b) + f(n)$$

Comparando con nuestra recurrencia $T(n) = 2T(n/2) + O(n)$, identificamos nuestras variables:
* $a = 2$ (número de subproblemas)
* $b = 2$ (factor por el que se divide el tamaño)
* $f(n) = n$ (el tiempo de combinación, quitando la constante de la notación $O$)

Ahora, tenemos una serie de pasos para poder aplicar dicho teorema.

**Paso 1: Calcular $n^{\log_b a}$**
Este término representa la cantidad de nodos en la base de nuestro árbol.
$$n^{\log_2 2} = n^1 = n$$

**Paso 2: Comparar $n^{\log_b a}$ con $f(n)$**
Comparamos nuestro resultado ($n$) con la función de costo ($n$). 
Vemos que **$n = n$** (ambas crecen polinomialmente al mismo ritmo). 

**Paso 3: Aplicar el Caso correspondiente**
Como $f(n) = \Theta(n^{\log_b a})$, caemos exactamente en el **Caso 2** del Teorema Maestro. La regla para el Caso 2 nos dicta que si son iguales las funciones, la complejidad se obtiene multiplicando por $\log n$:

$$T(n) = \Theta(n^{\log_b a} \log n)$$

Sustituyendo nuestro valor:
$$T(n) = \Theta(n \log n)$$

**Conclusión:**
Aplicando el Teorema Maestro, demostramos que la complejidad de Merge Sort es **$O(n \log n)$**. Esto es matemáticamente equivalente a calcular el costo por nivel ($n$) multiplicado por la altura del árbol ($\log_2 n$).

## Respuesta 1.3

Ilustra Partition sobre A = ⟨13, 19, 9, 5, 12, 8, 7, 4, 21, 2, 6, 11⟩.
¿Por qué Quick Sort tiene O(n²) en el peor caso pero O(n log n) en promedio?

# Análisis del Algoritmo: Quick Sort y Partition

## 1. Ilustración de la función Partition

**Arreglo original:** `A = [13, 19, 9, 5, 12, 8, 7, 4, 21, 2, 6, 11]`
* **Pivote:** Seleccionamos el último elemento, `x = 11`.
* **Objetivo:** Mover todos los elementos menores o iguales a 11 a la izquierda, y los mayores a la derecha. Usaremos dos índices, donde los elementos menores se van intercambiando al frente.

**Iteraciones:**
* Comparamos 13 y 19 con el pivote 11. Son mayores, no hacemos nada.
* `9 <= 11`: Lo intercambiamos con el primer elemento mayor (13). 
  `A = [9, 19, 13, 5, 12, 8, 7, 4, 21, 2, 6, 11]`
* `5 <= 11`: Lo intercambiamos con 19. 
  `A = [9, 5, 13, 19, 12, 8, 7, 4, 21, 2, 6, 11]`
* `12 > 11`: No hacemos nada.
* `8 <= 11`: Lo intercambiamos con 13.
  `A = [9, 5, 8, 19, 12, 13, 7, 4, 21, 2, 6, 11]`
* `7 <= 11`: Lo intercambiamos con 19.
  `A = [9, 5, 8, 7, 12, 13, 19, 4, 21, 2, 6, 11]`
* `4 <= 11`: Lo intercambiamos con 12.
  `A = [9, 5, 8, 7, 4, 13, 19, 12, 21, 2, 6, 11]`
* `21 > 11`: No hacemos nada.
* `2 <= 11`: Lo intercambiamos con 13.
  `A = [9, 5, 8, 7, 4, 2, 19, 12, 21, 13, 6, 11]`
* `6 <= 11`: Lo intercambiamos con 19.
  `A = [9, 5, 8, 7, 4, 2, 6, 12, 21, 13, 19, 11]`

Al terminar de recorrer, colocamos el pivote (11) en su posición final, intercambiándolo con el primer elemento mayor que encontramos (12).

**Arreglo particionado:** `[9, 5, 8, 7, 4, 2, 6, 11, 21, 13, 19, 12]`
*(Nota: El pivote 11 está en su posición definitiva. Todo a su izquierda es menor, todo a su derecha es mayor).*

---

## 2. Complejidad en el Peor Caso: $O(n^2)$

El peor caso de Quick Sort se presenta cuando el arreglo **ya está ordenado** (o totalmente invertido) y sistemáticamente escogemos como pivote el último (o el primer) elemento. 

Como el pivote resulta ser el elemento más grande, la función `Partition` no divide el problema en dos mitades, sino que deja un subarreglo de tamaño $n-1$ y otro vacío. Esto genera un **árbol binario degenerado o incompleto** (una sola rama hacia la izquierda), donde se tienen que comparar todos los elementos en cada nivel:

    [0, 1, 2, ..., n-1]    <-- Pivote: n-1  |  (n-1) comparaciones
          /       \
         /       [ ] (Vacío)
    [0, 1, ..., n-2]       <-- Pivote: n-2  |  (n-2) comparaciones
        /         \
       /         [ ]
     ...                   <-- ...          |  ... comparaciones
     /
    [0, 1]                 <-- Pivote: 1    |  1 comparación (n-n+1)

Aquí tenemos una serie donde sumamos el número de comparaciones por cada nivel del árbol. La suma del total de operaciones $T(n)$ forma la serie de Gauss:

$$T(n) = (n-1) + (n-2) + \dots + 1 = \frac{n(n+1)}{2}$$

### Demostración formal con notación Big-O

Usando la definición de $O(n^2)$, debemos probar que $f(n) \le c_1 \cdot n^2$ para constantes positivas $c_1, n_0$.
Si $f(n) = \frac{n^2 + n}{2}$, y proponemos que $c_1 = 1$, obtenemos:

$$\frac{n^2 + n}{2} \le n^2$$

$$n^2 + n \le 2n^2$$

$$n \le n^2$$

Como la desigualdad se cumple para todo $n \ge 1$, entocnes QuickSort en su peor caso pertenece a la familia de funciones  **$O(n^2)$**.

---

## 3. Complejidad en el Caso Promedio / Mejor Caso: $O(n \log n)$

En el caso promedio (y en el mejor de los casos), el pivote logra dividir el arreglo en dos mitades más o menos proporcionales. 
Cuando esto sucede, el árbol de recursión se vuelve **balanceado**. 

Para entender el costo, podemos usar el arreglo de nuestro ejercicio inicial para visualizar los niveles:

    Nivel 0:                       [13, 19, 9, 5, 12, 8, 7, 4, 21, 2, 6, 11]  -> n comparaciones
                                                     | (Pivote 11)
                                   /                                   \
    Nivel 1:         [9, 5, 8, 7, 4, 2, 6]            (11)            [21, 13, 19, 12]  -> n comparaciones
                        | (Pivote 6)                                    | (Pivote 12)
                       /            \                                  /            \
    Nivel 2:   [5, 4, 2]   (6)   [9, 8, 7]                      [ ]  (12)  [21, 13, 19] -> n comparaciones
                                                                               ...

* **Costo por nivel:** No importa cómo se distribuyan los subarreglos, si sumamos todos los elementos que se comparan en un mismo nivel horizontal del árbol, siempre haremos aproximadamente **$n$ comparaciones**.
* **Altura del árbol:** Al dividir el problema a la mitad iterativamente, la altura total del árbol es **$\log_2 n$**.

Cálculo formal de la altura del árbol

Para entender de dónde sale la complejidad final, en la parte de dividir la secuencia de números primero necesitamos preguntarnos: **¿Cuál es la "altura" del árbol?** Esto con el objetivo de saber cuántas veces necesitamos ordenar los elementos. 

Notamos que en cada nivel de la recursión donde dividimos el árbol idealmente, este se reduce a la mitad:

| Nivel | Tamaño del Subproblema |
| :---: | :--- |
| 0 | $n$ |
| 1 | $n/2$ |
| 2 | $n/4 = n/2^2$ |
| 3 | $n/8 = n/2^3$ |
| ... | ... |
| $k$ | $n/2^k$ |

Sabemos que la recursión de divisiones termina cuando, en lugar de tener varios elementos juntos, llegamos al caso base donde los arreglos son de tamaño 1 (las hojas del árbol). Esto expresado matemáticamente es:

$$\frac{n}{2^k} = 1$$

Despejando $k$ (que representa nuestra altura o número de niveles):

$$n = 2^k$$
$$k = \log_2 n = \lg n$$

Multiplicando el trabajo que hacemos en cada nivel por la cantidad total de niveles, llegamos a la conclusión visual e intuitiva de que el tiempo de ejecución es:

**$$O(n \log n)$$**

# Respuesta 1.4
Demuestra que ningún algoritmo de ordenamiento basado en comparaciones puede tener 
complejidad mejor que Ω(n log n). (Hint: usa el argumento del árbol de decisión)

# Límite Inferior para Algoritmos de Ordenamiento por Comparaciones

## 1. El Argumento del Árbol de Decisión

Cualquier algoritmo de ordenamiento que se base exclusivamente en comparar elementos (como Merge Sort, Quick Sort o HeapSort) puede modelarse conceptualmente mediante un **árbol de decisión binario**.

* **Nodos internos:** Representan una comparación entre dos elementos del arreglo (ej. ¿$a_i \le a_j$?).
* **Ramas:** Son los posibles resultados de esa comparación (Sí o No).
* **Hojas:** Representan una permutación final específica del arreglo, es decir, el arreglo ya ordenado.

Para un arreglo de tamaño $n$, sabemos que existen **$n!$ (n factorial) permutaciones posibles**. Para que un algoritmo sea correcto y pueda ordenar cualquier entrada posible, su árbol de decisión debe ser capaz de alcanzar cualquiera de esas permutaciones. Por lo tanto, el árbol debe tener, como mínimo, $n!$ hojas.

## 2. Relación entre Hojas y Altura del Árbol

Por las propiedades de los árboles binarios, sabemos que un árbol de altura $h$ tiene a lo sumo $2^h$ hojas. 

Si llamamos $L$ al número de hojas de nuestro árbol de decisión, se establece la siguiente desigualdad:

$$2^h \ge L \ge n!$$

Nuestro objetivo es encontrar la altura $h$, la cual representa el número máximo de comparaciones (el peor caso del algoritmo). Para despejar $h$, aplicamos el logaritmo base 2 en ambos lados de la inecuación:

$$h \ge \log_2(n!)$$
$$h \ge \lg(n!)$$

## 3. Demostración Matemática usando la Aproximación de Stirling

Para resolver $\lg(n!)$, utilizamos la **Aproximación de Stirling**, la cual nos proporciona una cota inferior asintótica muy útil para la función factorial:

$$n! > \left(\frac{n}{e}\right)^n$$

Sustituimos esta aproximación en nuestra inecuación de la altura:

$$h \ge \lg\left( \left(\frac{n}{e}\right)^n \right)$$

Ahora, aplicamos la propiedad de los logaritmos para exponentes ($\log(x^y) = y \log x$):

$$h \ge n \cdot \lg\left(\frac{n}{e}\right)$$

A continuación, aplicamos la propiedad de los logaritmos para el cociente ($\log(x/y) = \log x - \log y$):

$$h \ge n (\lg n - \lg e)$$

Desarrollamos el producto para separar los términos:

$$h \ge n \lg n - n \lg e$$

### Conclusión Asintótica

En la expresión final $n \lg n - n \lg e$, analizamos el peso de cada término:
1. $n \lg e$ es simplemente una función lineal, ya que $\lg e$ es una constante (aprox. $1.44$).
2. $n \lg n$ es una función linealítmica, la cual crece mucho más rápido y domina la ecuación cuando $n$ tiende a infinito.

Al descartar los términos de menor orden y las constantes, demostramos formalmente que la altura $h$ del árbol (el número mínimo de comparaciones requeridas) está acotada inferiormente por:

**$$h = \Omega(n \log n)$$**

Con esto queda demostrado el Teorema: **Ningún algoritmo de ordenamiento basado en comparaciones puede tener una complejidad temporal en el peor de los casos mejor que $\Omega(n \log n)$.**


