from concurrent.futures import ThreadPoolExecutor
from ejecutar import prepare, run

if __name__ == '__main__':
    prepare()
    with ThreadPoolExecutor(max_workers=5) as pool:
        tasks = [pool.submit(run, case, seed, seed == 1, 2026)
                 for seed in range(1, 6) for case in ('control', 'fernandez_padilla')]
        for task in tasks:
            task.result()
