import time
import random
import statistics
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt


def merge(left: list[int], right: list[int]) -> list[int]:
    lista_ordenada = []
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
    if len(arr) <= 1:
        return arr
    mid = len(arr) // 2
    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])
    return merge(left, right)


def quick_sort(arr: list[int]) -> list[int]:
    if len(arr) <= 1:
        return arr
    pivot = arr[len(arr) // 2]
    left = [x for x in arr if x < pivot]
    middle = [x for x in arr if x == pivot]
    right = [x for x in arr if x > pivot]
    return quick_sort(left) + middle + quick_sort(right)


def time_algorithm(func, data):
    start = time.perf_counter()
    func(data)
    end = time.perf_counter()
    return end - start


def benchmark(sizes, repetitions=3):
    results = {"merge_sort": [], "quick_sort": []}
    for n in sizes:
        times_merge = []
        times_quick = []
        for _ in range(repetitions):
            data = [random.randint(0, n * 10) for _ in range(n)]
            # copy so both algorithms receive same data
            d1 = list(data)
            d2 = list(data)
            t_merge = time_algorithm(merge_sort, d1)
            t_quick = time_algorithm(quick_sort, d2)
            times_merge.append(t_merge)
            times_quick.append(t_quick)
        results["merge_sort"].append(statistics.mean(times_merge))
        results["quick_sort"].append(statistics.mean(times_quick))
        print(f"n={n}: merge={results['merge_sort'][-1]:.4f}s, quick={results['quick_sort'][-1]:.4f}s")
    return results


def plot_results(sizes, results, out_path):
    plt.figure(figsize=(9, 6))
    plt.plot(sizes, results["merge_sort"], marker="o", label="Merge Sort")
    plt.plot(sizes, results["quick_sort"], marker="s", label="Quick Sort")
    plt.xlabel("n (tamaño de la lista)")
    plt.ylabel("Tiempo (segundos)")
    plt.title("Comparación: Merge Sort vs Quick Sort")
    plt.xticks(sizes)
    plt.grid(True, linestyle="--", alpha=0.6)
    plt.legend()
    for alg in ("merge_sort", "quick_sort"):
        for x, y in zip(sizes, results[alg]):
            plt.annotate(f"{y:.3f}", (x, y), textcoords="offset points", xytext=(0, 6), ha='center', fontsize=8)
    plt.tight_layout()
    plt.savefig(out_path)
    print(f"Gráfica guardada en: {out_path}")


if __name__ == "__main__":
    sizes = [1000, 5000, 10000, 20000]
    results = benchmark(sizes, repetitions=3)
    out_file = "comparacion_plot.png"
    plot_results(sizes, results, out_file)
