#!/usr/bin/env python3
"""
Benchmark y gráfica de tiempo de ejecución para insertion_sort (solucion.py).

Genera arreglos aleatorios de tamaños crecientes, mide el tiempo promedio
de ejecución de `insertion_sort` y guarda/mostrar la gráfica usando matplotlib.

Uso ejemplo:
    python3 plot_insertion.py --max-n 1200 --step 200 --trials 5 --save insertion.png

El script intentará importar `solucion.insertion_sort` asumiendo que
`plot_insertion.py` se ejecuta desde el directorio `practica_01` o desde su
directorio padre; si la importación falla, carga dinámicamente el archivo
`solucion.py` desde el mismo directorio.
"""
from __future__ import annotations

import argparse
import sys
import time
import random
import statistics
from pathlib import Path
from typing import List

try:
    import matplotlib.pyplot as plt
except Exception as e:  # pragma: no cover - runtime environment may not have matplotlib
    print("matplotlib no está instalado. Instálalo con: pip install matplotlib")
    raise


def import_insertion_sort() -> callable:
    """Intentar importar insertion_sort desde `solucion.py` en el mismo directorio.

    Devuelve la función insertion_sort.
    """
    # Añadir el directorio del script al sys.path para facilitar import
    script_dir = Path(__file__).resolve().parent
    if str(script_dir) not in sys.path:
        sys.path.insert(0, str(script_dir))

    try:
        # Intentar import normal
        from solucion import insertion_sort  # type: ignore

        return insertion_sort
    except Exception:
        # Cargar dinámicamente si import directo falla
        import importlib.util

        solucion_path = script_dir / "solucion.py"
        if not solucion_path.exists():
            raise FileNotFoundError(f"No se encontró {solucion_path}")

        spec = importlib.util.spec_from_file_location("solucion", str(solucion_path))
        module = importlib.util.module_from_spec(spec)
        assert spec and spec.loader
        spec.loader.exec_module(module)  # type: ignore
        return getattr(module, "insertion_sort")


def measure_time(func: callable, arr: List[int], trials: int = 3) -> float:
    """Mide el tiempo promedio de `func(arr_copy)` en segundos sobre `trials` repeticiones.

    `func` se espera que modifique la lista in-place (como insertion_sort).
    """
    times: List[float] = []
    for _ in range(trials):
        a = arr.copy()
        t0 = time.perf_counter()
        func(a)
        t1 = time.perf_counter()
        times.append(t1 - t0)
    return statistics.mean(times)


def make_random_array(n: int, max_value: int | None = None) -> List[int]:
    if max_value is None:
        max_value = max(1, n)
    return [random.randint(0, max_value) for _ in range(n)]


def run_benchmark(insertion_sort_func: callable, sizes: List[int], trials: int, seed: int | None = None):
    if seed is not None:
        random.seed(seed)

    avg_times: List[float] = []
    for n in sizes:
        arr = make_random_array(n)
        t = measure_time(insertion_sort_func, arr, trials=trials)
        print(f"n={n:5d} -> {t:.6f} s (promedio de {trials} runs)")
        avg_times.append(t)
    return avg_times


def plot_results(sizes: List[int], times: List[float], out: Path | None = None):
    try:
        plt.style.use("seaborn")
    except Exception:
        # Algunos entornos no incluyen el estilo 'seaborn'; usar el estilo por defecto
        pass
    fig, ax = plt.subplots(figsize=(8, 5))
    ax.plot(sizes, times, marker="o", label="insertion_sort (promedio)")

    # Añadir curva teórica ~ n^2 ajustada al primer punto para comparación
    try:
        c = times[0] / (sizes[0] ** 2)
        theo = [c * (n ** 2) for n in sizes]
        ax.plot(sizes, theo, linestyle="--", label=r"c * n^2 (ajustada)")
    except Exception:
        pass

    ax.set_xlabel("tamaño n")
    ax.set_ylabel("tiempo (s)")
    ax.set_title("Benchmark: insertion_sort")
    ax.legend()
    ax.grid(True, which="both", ls="--", lw=0.5)

    plt.tight_layout()
    if out:
        fig.savefig(str(out), dpi=200)
        print(f"Gráfica guardada en: {out}")
    else:
        plt.show()


def parse_args():
    p = argparse.ArgumentParser(description="Benchmark y gráfica de insertion_sort")
    p.add_argument("--max-n", type=int, default=1200, help="Tamaño máximo (n)")
    p.add_argument("--min-n", type=int, default=100, help="Tamaño mínimo (n)")
    p.add_argument("--step", type=int, default=200, help="Incremento entre tamaños")
    p.add_argument("--trials", type=int, default=5, help="Repeticiones por tamaño (promedio)")
    p.add_argument("--seed", type=int, default=None, help="Semilla aleatoria (opcional)")
    p.add_argument("--save", type=str, default=None, help="Ruta para guardar la imagen PNG (si no se proporciona, se muestra)" )
    return p.parse_args()


def main():
    args = parse_args()
    sizes = list(range(args.min_n, args.max_n + 1, args.step))
    insertion_sort_func = import_insertion_sort()
    times = run_benchmark(insertion_sort_func, sizes, trials=args.trials, seed=args.seed)

    out = Path(args.save) if args.save else None
    plot_results(sizes, times, out=out)


if __name__ == "__main__":
    main()