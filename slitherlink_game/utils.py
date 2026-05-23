import multiprocessing


def worker(func, args, out_dict):
    out_dict["out"] = func(*args)


def run_with_timeout(func, args=(), timeout=10):
    while True:
        with multiprocessing.Manager() as manager:
            result = manager.dict()
            process = multiprocessing.Process(target=worker, args=(func, args, result))
            process.start()
            process.join(timeout)

            if process.is_alive():
                process.terminate()
                process.join()
                continue

            return result.get("out")
