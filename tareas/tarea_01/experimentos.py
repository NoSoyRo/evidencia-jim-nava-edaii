## Ejercicio 2.16

import random
import sys
import time
from pathlib import Path

import matplotlib.pyplot as plt

#Insertion Sort
def insertion_sort(arr: list[int]) -> list[int]:
	"""Ordena una lista usando Insertion Sort."""
	for i in range(1, len(arr)):
		key = arr[i]
		j = i - 1
		while j >= 0 and arr[j] > key:
			arr[j + 1] = arr[j]
			j -= 1
		arr[j + 1] = key
	return arr

#Merge Sort
def merge(left: list[int], right: list[int]) -> list[int]:
	"""Fusiona dos listas ordenadas en una sola lista ordenada."""
	lista_ordenada: list[int] = []
	i = j = 0

	while i < len(left) and j < len(right):
		if left[i] <= right[j]:
			lista_ordenada.append(left[i])
			i += 1
		else:
			lista_ordenada.append(right[j])
			j += 1

	lista_ordenada.extend(left[i:])
	lista_ordenada.extend(right[j:])
	return lista_ordenada


def merge_sort(arr: list[int]) -> list[int]:
	"""Ordena una lista usando Merge Sort."""
	if len(arr) <= 1:
		return arr

	mitad = len(arr) // 2
	left = merge_sort(arr[:mitad])
	right = merge_sort(arr[mitad:])
	return merge(left, right)

#"Quick Sort"
def partition(arr: list[int], low: int, high: int) -> int:
	"""Particiona el arreglo usando el ultimo elemento como pivote."""
	pivote = arr[high]
	i = low - 1

	for j in range(low, high):
		if arr[j] <= pivote:
			i += 1
			arr[i], arr[j] = arr[j], arr[i]

	arr[i + 1], arr[high] = arr[high], arr[i + 1]
	return i + 1


def quick_sort_inplace(arr: list[int], low: int = 0, high: int | None = None) -> None:
	"""Ordena in-place usando Quick Sort."""
	if high is None:
		high = len(arr) - 1

	if low < high:
		pi = partition(arr, low, high)
		quick_sort_inplace(arr, low, pi - 1)
		quick_sort_inplace(arr, pi + 1, high)


def quick_sort_last_pivot(arr: list[int]) -> list[int]:
	"""Quick Sort usando pivote final (version in-place y retorno por conveniencia)."""
	quick_sort_inplace(arr)
	return arr


def quick_sort(arr: list[int]) -> list[int]:
	"""Ordena una lista usando Quick Sort y retorna una nueva lista."""
	if len(arr) <= 1:
		return arr

	pivote = arr[len(arr) // 2]
	left = quick_sort([x for x in arr if x < pivote])
	middle = [x for x in arr if x == pivote]
	right = quick_sort([x for x in arr if x > pivote])
	return left + middle + right



def quick_sort_random_pivot(arr: list[int]) -> list[int]:
	"""Ordena una lista usando Quick Sort con pivote aleatorio."""
	if len(arr) <= 1:
		return arr

	pivote = random.choice(arr)
	left = quick_sort_random_pivot([x for x in arr if x < pivote])
	middle = [x for x in arr if x == pivote]
	right = quick_sort_random_pivot([x for x in arr if x > pivote])
	return left + middle + right



#Heap Sort
def heapify(arr: list[int], n: int, i: int) -> None:
	"""Convierte un subarbol con raiz en i en max-heap."""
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
	"""Ordena una lista usando Heap Sort."""
	n = len(arr)

	for i in range(n // 2 - 1, -1, -1):
		heapify(arr, n, i)

	for i in range(n - 1, 0, -1):
		arr[0], arr[i] = arr[i], arr[0]
		heapify(arr, i, 0)

	return arr


def ejecutar_algoritmo(funcion, datos: list[int]) -> list[int]:
	"""Ejecuta un algoritmo de ordenamiento sobre una copia de los datos."""
	copia = datos.copy()
	if funcion is quick_sort_inplace:
		quick_sort_inplace(copia)
		return copia
	return funcion(copia)


def medir_tiempos(tamanos: list[int]) -> dict[str, list[float]]:
	"""Mide tiempos de ejecucion para los 5 algoritmos en tamaños dados."""
	algoritmos = [
		("Insertion Sort", insertion_sort),
		("Merge Sort", merge_sort),
		("Quick Sort", quick_sort),
		("Quick Sort (Random Pivot)", quick_sort_random_pivot),
		("Heap Sort", heap_sort),
	]

	tiempos: dict[str, list[float]] = {nombre: [] for nombre, _ in algoritmos}

	for n in tamanos:
		arreglo_base = [random.randint(0, 100000) for _ in range(n)]
		for nombre, funcion in algoritmos:
			inicio = time.perf_counter()
			ejecutar_algoritmo(funcion, arreglo_base)
			fin = time.perf_counter()
			tiempos[nombre].append(fin - inicio)

	return tiempos


def construir_entrada_caso(n: int, caso: str) -> list[int]:
	"""Construye datos segun el tipo de caso especial solicitado."""
	if caso == "ordenadas":
		return list(range(n))
	if caso == "inverso":
		return list(range(n, 0, -1))
	if caso == "repetidos":
		# Rango pequeno para forzar muchas repeticiones.
		return [random.randint(0, 20) for _ in range(n)]
	raise ValueError(f"Caso no soportado: {caso}")


def medir_tiempos_casos_especiales(
	tamanos: list[int], casos: list[tuple[str, str]]
) -> dict[str, dict[str, list[float]]]:
	"""Mide tiempos para casos especiales por tipo de entrada."""
	algoritmos = [
		("Insertion Sort", insertion_sort),
		("Merge Sort", merge_sort),
		("Quick Sort", quick_sort),
		("Quick Sort (Pivote Final)", quick_sort_last_pivot),
		("Quick Sort (Random Pivot)", quick_sort_random_pivot),
		("Heap Sort", heap_sort),
	]
	max_n_quick_pivote_final = 5000

	resultados: dict[str, dict[str, list[float]]] = {}
	for _, clave_caso in casos:
		resultados[clave_caso] = {nombre: [] for nombre, _ in algoritmos}

	for n in tamanos:
		for _, clave_caso in casos:
			arreglo_base = construir_entrada_caso(n, clave_caso)
			for nombre, funcion in algoritmos:
				if (
					nombre == "Quick Sort (Pivote Final)"
					and n > max_n_quick_pivote_final
				):
					# Evita tiempos excesivos en el peor caso O(n^2) para n grandes.
					resultados[clave_caso][nombre].append(float("nan"))
					continue

				inicio = time.perf_counter()
				ejecutar_algoritmo(funcion, arreglo_base)
				fin = time.perf_counter()
				resultados[clave_caso][nombre].append(fin - inicio)

	return resultados


def guardar_grafica_casos_especiales(
	tamanos: list[int],
	resultados: dict[str, dict[str, list[float]]],
	casos: list[tuple[str, str]],
	ruta_salida: Path,
) -> None:
	"""Guarda grafica con subplots para casos ordenado, inverso y repetidos."""
	ruta_salida.parent.mkdir(parents=True, exist_ok=True)

	fig, axes = plt.subplots(1, 3, figsize=(18, 5), sharey=True)
	for i, (titulo, clave_caso) in enumerate(casos):
		ax = axes[i]
		for nombre, valores in resultados[clave_caso].items():
			ax.plot(tamanos, valores, marker="o", linewidth=1.8, label=nombre)

		ax.set_title(f"Comparación - {titulo}")
		ax.set_xlabel("Tamano de entrada (n)")
		ax.grid(True, alpha=0.3)

	axes[0].set_ylabel("Tiempo (segundos)")
	handles, labels = axes[0].get_legend_handles_labels()
	fig.legend(handles, labels, loc="upper center", ncol=3)
	fig.suptitle("Comparación: Casos Especiales", y=1.05)
	fig.tight_layout()
	fig.savefig(ruta_salida, dpi=200, bbox_inches="tight")
	plt.close(fig)


def guardar_grafica_comparacion(
	tamanos: list[int], tiempos: dict[str, list[float]], ruta_salida: Path
) -> None:
	"""Guarda la grafica comparativa tiempo vs tamano de entrada."""
	ruta_salida.parent.mkdir(parents=True, exist_ok=True)

	plt.figure(figsize=(10, 6))
	for nombre, valores in tiempos.items():
		plt.plot(tamanos, valores, marker="o", linewidth=2, label=nombre)

	plt.title("Comparación: Tiempo vs Tamaño de Entrada")
	plt.xlabel("Tamano de entrada (n)")
	plt.ylabel("Tiempo (segundos)")
	plt.grid(True, alpha=0.3)
	plt.legend()
	plt.tight_layout()
	plt.savefig(ruta_salida, dpi=200)
	plt.close()


if __name__ == "__main__":
	random.seed(42)
	sys.setrecursionlimit(100000)
	tamanos_entrada = [1000, 2000, 5000, 10000, 20000]
	tiempos = medir_tiempos(tamanos_entrada)

	ruta_imagen = Path(__file__).resolve().parent / "graficas" / "comparacion.png"
	guardar_grafica_comparacion(tamanos_entrada, tiempos, ruta_imagen)

	casos = [
		("Listas Ordenadas", "ordenadas"),
		("Listas en Orden Inverso", "inverso"),
		("Listas con Repetidos", "repetidos"),
	]
	resultados_casos = medir_tiempos_casos_especiales(tamanos_entrada, casos)
	ruta_casos = Path(__file__).resolve().parent / "graficas" / "casos_especiales.png"
	guardar_grafica_casos_especiales(
		tamanos_entrada, resultados_casos, casos, ruta_casos
	)

	print(f"Grafica guardada en: {ruta_imagen}")
	print(f"Grafica guardada en: {ruta_casos}")


