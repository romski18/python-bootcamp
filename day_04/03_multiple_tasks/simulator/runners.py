from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor
from time import perf_counter

from work import process


def measure(run, tasks, workers):
    # TODO: Start a timer with perf_counter()
    # TODO: Call run(tasks, workers) and keep its results
    # TODO: Return the results and the seconds that passed
    start = perf_counter()
    results = run(tasks, workers)
    end = perf_counter()
    passed = end - start
    return results, passed


def run_sequential(tasks, workers):
    # TODO: Call process(task) for each task, one after another
    # TODO: Return the results as a list. workers is not needed here
    results = []
    for task in tasks:
        result = process(task)
        results.append(result)

    return results

def run_threaded(tasks, workers):
    # TODO: Map process over the tasks with a ThreadPoolExecutor of max_workers=workers
    # TODO: Return the results as a list
    with ThreadPoolExecutor(max_workers=workers) as pool:
        results = list(pool.map(process, tasks))

    return results


def run_processes(tasks, workers):
    # TODO: Do the same with a ProcessPoolExecutor

    with ProcessPoolExecutor(max_workers=workers) as pool:
        results = list(pool.map(process, tasks))

    return results

