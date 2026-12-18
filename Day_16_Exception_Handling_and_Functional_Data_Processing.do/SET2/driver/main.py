"""Server Log Analytics: generators, iterators, grouping and performance."""
from collections import defaultdict
from datetime import datetime, timedelta
from functools import reduce
from itertools import groupby, chain, islice
from time import perf_counter
import tracemalloc
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[1]
SRC_DIR = BASE_DIR / "src"
LOG_FILE = SRC_DIR / "server.log"


def generate_log_file():
    """Generate 100,000 pipe-delimited records plus two malformed lines."""
    services = ["PaymentService", "UserService", "OrderService", "AuthService"]
    levels = ["ERROR", "INFO", "WARNING"]
    start = datetime(2026, 12, 3, 10, 0, 0)

    with LOG_FILE.open("w", encoding="utf-8") as file:
        file.write("INVALID LOG RECORD\n")
        for i in range(100000):
            timestamp = start + timedelta(seconds=i * 30)
            level = levels[i % len(levels)]
            service = services[i % len(services)]
            response_time = 100 + (i % 20) * 50
            if i == 100:
                response_time = "abc"
            file.write(
                f"{timestamp:%Y-%m-%d %H:%M:%S}|{level}|{service}|{response_time}\n"
            )


def read_logs(filename):
    """Yield parsed records; malformed lines are reported and skipped."""
    with filename.open("r", encoding="utf-8") as file:
        for line_number, line in enumerate(file, start=1):
            try:
                timestamp, level, service, response_time = line.strip().split("|")
                record = {
                    "timestamp": datetime.strptime(timestamp, "%Y-%m-%d %H:%M:%S"),
                    "level": level,
                    "service": service,
                    "response_time": int(response_time),
                }
                yield record
            except ValueError as error:
                print(f"Malformed line {line_number}: {error}")
                continue


def get_hour(record):
    return record["timestamp"].replace(minute=0, second=0, microsecond=0)


def measure_memory(function):
    tracemalloc.start()
    start_time = perf_counter()
    result = function()
    elapsed = perf_counter() - start_time
    current, peak = tracemalloc.get_traced_memory()
    tracemalloc.stop()
    return result, elapsed, peak


def main():
    SRC_DIR.mkdir(parents=True, exist_ok=True)
    generate_log_file()

    print("TASK 1: GENERATOR")
    records = list(read_logs(LOG_FILE))
    for record in records[:3]:
        print(record)
    print("Total valid records:", len(records))

    print("\nTASK 2: HOURLY ERROR ANALYSIS")
    error_logs = [record for record in records if record["level"] == "ERROR"]
    sorted_errors = sorted(error_logs, key=get_hour)
    error_groups = [
        (hour, list(group))
        for hour, group in groupby(sorted_errors, key=get_hour)
    ]
    print("ERROR COUNTS PER HOUR:")
    for hour, group in error_groups:
        print(f"{hour:%Y-%m-%d %H:00} -> {len(group)}")

    all_errors = chain.from_iterable(group for _, group in error_groups)
    print("\nFIRST 10 ERRORS:")
    for record in islice(all_errors, 10):
        print(record)

    print("\nTASK 3: SERVICE-WISE ANALYSIS")
    errors_by_service = defaultdict(list)
    service_records = defaultdict(list)
    for record in records:
        service_records[record["service"]].append(record)
        if record["level"] == "ERROR":
            errors_by_service[record["service"]].append(record)

    print("ERROR COUNT BY SERVICE:")
    for service, group in sorted(errors_by_service.items()):
        print(f"{service}: {len(group)} errors")

    average_response_time = {
        service: sum(record["response_time"] for record in group) / len(group)
        for service, group in service_records.items()
    }
    print("\nAVERAGE RESPONSE TIME BY SERVICE:")
    for service, average in sorted(average_response_time.items()):
        print(f"{service}: {average:.2f} ms")

    print("\nTASK 4: MAXIMUM RESPONSE TIME")
    response_times = [
        record["response_time"]
        for group in service_records.values()
        for record in group
    ]
    maximum_reduce = reduce(lambda first, second: first if first > second else second, response_times, 0)
    maximum_builtin = max(response_times, default=0)
    print("Maximum using reduce():", maximum_reduce)
    print("Maximum using max():", maximum_builtin)
    print("Both results match:", maximum_reduce == maximum_builtin)

    print("\nTASK 5: PERFORMANCE COMPARISON")

    def comprehension_version():
        return [record for record in records if record["level"] == "ERROR"]

    def loop_version():
        result = []
        for record in records:
            if record["level"] == "ERROR":
                result.append(record)
        return result

    comprehension_result, comprehension_time, comprehension_memory = measure_memory(
        comprehension_version
    )
    loop_result, loop_time, loop_memory = measure_memory(loop_version)

    print("Comprehension records:", len(comprehension_result))
    print("Loop records:", len(loop_result))
    print("\nCOMPREHENSION:")
    print(f"Time: {comprehension_time:.4f} seconds")
    print(f"Peak memory: {comprehension_memory / 1024:.2f} KB")
    print("\nEXPLICIT LOOP:")
    print(f"Time: {loop_time:.4f} seconds")
    print(f"Peak memory: {loop_memory / 1024:.2f} KB")
    print("\nBoth methods produce the same result:", comprehension_result == loop_result)
    print("All tasks completed successfully.")


if __name__ == "__main__":
    main()
