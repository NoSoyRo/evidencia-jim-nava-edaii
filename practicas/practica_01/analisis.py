"""
Generación de gráficas de tiempos de ejecución para Insertion Sort.

Genera tiempos para entradas aleatorias, mejor caso (lista ya ordenada)
y peor caso (lista en orden inverso) para tamaños n =
[100, 500, 1000, 2000, 5000]. Guarda las gráficas en el directorio
`plots/` junto con una gráfica comparativa. Cada gráfica incluye la
forma teórica aproximada (T(n) ≈ c n^2) con el coeficiente ajustado y R^2.

Uso: ejecutar el archivo con Python. Requiere `matplotlib`.
"""

from __future__ import annotations

import os
import random
import time
from typing import List, Tuple

import math

try:
	import matplotlib.pyplot as plt
except Exception as e:  # pragma: no cover - visual/runtime dependency
	raise RuntimeError("matplotlib is required to run this script") from e

# Usar las implementaciones proporcionadas en `solucion.py`
try:
	from solucion import insertion_sort, insertion_sort_desc
except Exception:
	# Si se ejecuta desde otra ruta, intentar import relativo
	from practicas.practica_01.solucion import insertion_sort, insertion_sort_desc


def time_function(func, data: List[int]) -> float:
	start = time.perf_counter()
	func(data)
	end = time.perf_counter()
	return end - start


def fit_quadratic(n_list: List[int], times: List[float]) -> Tuple[float, float]:
	"""Ajusta y = c * n^2 usando mínimos cuadrados y devuelve (c, r2)."""
	x = [n * n for n in n_list]
	# compute slope c for y = c * x
	num = sum(t * xi for t, xi in zip(times, x))
	den = sum(xi * xi for xi in x)
	if den == 0:
		return 0.0, 0.0
	c = num / den
	# R^2
	y_mean = sum(times) / len(times)
	ss_tot = sum((t - y_mean) ** 2 for t in times)
	ss_res = sum((t - c * xi) ** 2 for t, xi in zip(times, x))
	r2 = 1 - ss_res / ss_tot if ss_tot != 0 else 0.0
	return c, r2


def make_plot(n_list: List[int], times: List[float], title: str, filename: str) -> None:
	try:
		plt.style.use("seaborn-darkgrid")
	except Exception:
		plt.style.use("ggplot")
	fig, ax = plt.subplots(figsize=(8, 5))
	ax.plot(n_list, times, "o-", label="Mediciones", color="#1f77b4")

	c, r2 = fit_quadratic(n_list, times)
	n_fit = list(range(min(n_list), max(n_list) + 1))
	fit_vals = [c * (n * n) for n in n_fit]
	ax.plot(n_fit, fit_vals, "--", label=f"Ajuste: {c:.3e} n^2", color="#ff7f0e")

	ax.set_title(title, fontsize=14)
	ax.set_xlabel("n (tamaño de la lista)")
	ax.set_ylabel("Tiempo (segundos)")
	ax.legend()
	ax.grid(True, linestyle="--", alpha=0.4)

	# Añadir la ecuación y R^2 en la esquina
	eq_text = f"T(n) ≈ {c:.3e}·n^2\nR^2 = {r2:.4f}"
	ax.text(0.02, 0.95, eq_text, transform=ax.transAxes, fontsize=10,
			verticalalignment="top", bbox=dict(boxstyle="round", facecolor="white", alpha=0.8))

	os.makedirs(os.path.dirname(filename), exist_ok=True)
	fig.tight_layout()
	fig.savefig(filename, dpi=200)
	plt.close(fig)


def make_best_worst_plot(n_list: List[int], best_trials: List[List[float]], worst_trials: List[List[float]],
						 title: str, filename: str) -> None:
	"""Dibuja en la misma imagen mejor y peor caso con puntos por trial.

	best_trials y worst_trials son listas de listas: por cada n, una lista con
	los tiempos de cada trial.
	"""
	try:
		plt.style.use("seaborn-darkgrid")
	except Exception:
		plt.style.use("ggplot")

	# calcular promedios
	times_best_avg = [sum(ts) / len(ts) for ts in best_trials]
	times_worst_avg = [sum(ts) / len(ts) for ts in worst_trials]
	# usar la máxima observada para representar la cota superior (peor caso observado)
	times_worst_max = [max(ts) for ts in worst_trials]

	fig, ax = plt.subplots(figsize=(9, 6))

	# Graficar puntos de cada trial con un jitter horizontal pequeño
	for i, n in enumerate(n_list):
		for t in best_trials[i]:
			x = n + random.uniform(-0.02 * n, 0.02 * n)
			ax.scatter(x, t, color="#2ca02c", alpha=0.6, s=18)
		for t in worst_trials[i]:
			x = n + random.uniform(-0.02 * n, 0.02 * n)
			ax.scatter(x, t, color="#d62728", alpha=0.6, s=18)

	# Líneas de tendencia: mejor (promedio) y peor (max observado)
	ax.plot(n_list, times_best_avg, "-", label="Mejor (promedio)", color="#2ca02c")
	ax.plot(n_list, times_worst_max, "-", label="Peor (max observado)", color="#d62728")

	# Ajuste n^2 para el peor caso (usar max observado)
	c_w, r2_w = fit_quadratic(n_list, times_worst_max)
	n_fit = list(range(min(n_list), max(n_list) + 1))
	ax.plot(n_fit, [c_w * (nn * nn) for nn in n_fit], "--", label=f"Ajuste Peor: {c_w:.3e} n^2", color="#9467bd")

	ax.set_title(title, fontsize=14)
	ax.set_xlabel("n (tamaño)")
	ax.set_ylabel("Tiempo (s)")
	ax.legend()
	ax.grid(True, linestyle="--", alpha=0.4)

	summary = f"Ajuste peor: {c_w:.3e}·n^2, R^2={r2_w:.4f}"
	ax.text(0.02, 0.02, summary, transform=ax.transAxes, fontsize=9,
			verticalalignment="bottom", bbox=dict(boxstyle="round", facecolor="white", alpha=0.8))

	fig.tight_layout()
	os.makedirs(os.path.dirname(filename), exist_ok=True)
	fig.savefig(filename, dpi=200)
	plt.close(fig)


def run_analysis():
	ns = [100, 500, 1000, 2000, 5000]
	trials = 3
	plots_dir = os.path.join(os.path.dirname(__file__), "plots")
	os.makedirs(plots_dir, exist_ok=True)

	def run_for_func(func, func_label: str) -> None:
		# Random / average case
		times_random: List[float] = []
		for n in ns:
			t_list = []
			for _ in range(trials):
				data = [random.randint(0, n) for _ in range(n)]
				t = time_function(func, data)
				t_list.append(t)
			avg = sum(t_list) / len(t_list)
			times_random.append(avg)

		make_plot(ns, times_random, f"{func_label} - Listas aleatorias (caso promedio)",
				  os.path.join(plots_dir, f"{func_label}_random.png"))

		# Best case: input already in the preferred order
		times_best: List[float] = []
		best_trials: List[List[float]] = []
		for n in ns:
			t_list = []
			for _ in range(trials):
				if func is insertion_sort:
					data = list(range(n))  # sorted ascending
				else:
					data = list(range(n, 0, -1))  # sorted descending for insertion_sort_desc
				t = time_function(func, data)
				t_list.append(t)
			best_trials.append(t_list)
			times_best.append(sum(t_list) / len(t_list))

		make_plot(ns, times_best, f"{func_label} - Mejor caso (lista ordenada)",
				  os.path.join(plots_dir, f"{func_label}_best.png"))

		# Worst case: input in opposite order
		times_worst: List[float] = []
		worst_trials: List[List[float]] = []
		for n in ns:
			t_list = []
			for _ in range(trials):
				if func is insertion_sort:
					data = list(range(n, 0, -1))  # reverse order
				else:
					data = list(range(n))  # reverse order for descending sorter
				t = time_function(func, data)
				t_list.append(t)
			worst_trials.append(t_list)
			times_worst.append(sum(t_list) / len(t_list))

		make_plot(ns, times_worst, f"{func_label} - Peor caso (lista inversa)",
				  os.path.join(plots_dir, f"{func_label}_worst.png"))

		# Combined best+worst plot with trial points
		make_best_worst_plot(ns, best_trials, worst_trials,
							 f"{func_label} - Mejor vs Peor (trials)",
							 os.path.join(plots_dir, f"{func_label}_best_worst.png"))

		# Comparative plot per function
		try:
			plt.style.use("seaborn-darkgrid")
		except Exception:
			plt.style.use("ggplot")
		fig, ax = plt.subplots(figsize=(9, 6))
		ax.plot(ns, times_random, "o-", label="Aleatoria (promedio)")
		ax.plot(ns, times_best, "s-", label="Mejor (ordenada)")
		ax.plot(ns, times_worst, "^-", label="Peor (inversa)")

		c_rand, r2_rand = fit_quadratic(ns, times_random)
		n_fit = list(range(min(ns), max(ns) + 1))
		ax.plot(n_fit, [c_rand * (n * n) for n in n_fit], "--", label=f"Ajuste n^2 ({c_rand:.3e})")

		ax.set_title(f"Comparativa {func_label}: mejor / promedio / peor", fontsize=14)
		ax.set_xlabel("n (tamaño)")
		ax.set_ylabel("Tiempo (s)")
		ax.legend()
		ax.grid(True, linestyle="--", alpha=0.4)

		summary_text = f"Mediciones: trials={trials}, ns={ns}\nAjuste (random): {c_rand:.3e}·n^2, R^2={r2_rand:.4f}"
		ax.text(0.02, 0.02, summary_text, transform=ax.transAxes, fontsize=9,
				verticalalignment="bottom", bbox=dict(boxstyle="round", facecolor="white", alpha=0.8))

		fig.tight_layout()
		fig.savefig(os.path.join(plots_dir, f"{func_label}_comparative.png"), dpi=200)
		plt.close(fig)

	# Ejecutar para ambas implementaciones desde `solucion.py`
	run_for_func(insertion_sort, "insertion_sort")
	run_for_func(insertion_sort_desc, "insertion_sort_desc")


if __name__ == "__main__":
	run_analysis()