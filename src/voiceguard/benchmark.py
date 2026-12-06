import os
import platform
import statistics
import time

from .processor import process_record
from .synthetic_data import generate_calls


def benchmark(engine, count):
    records = generate_calls(count)
    latencies_ms = []
    errors = 0
    violations_found = 0
    informational_events = 0
    start = time.perf_counter()

    for index, row in enumerate(records):
        item_start = time.perf_counter()
        try:
            call = process_record(row, index)
            findings = engine.audit(call)
            violations_found += sum(not finding.informational for finding in findings)
            informational_events += sum(finding.informational for finding in findings)
        except Exception:
            errors += 1
        latencies_ms.append((time.perf_counter() - item_start) * 1000)

    elapsed = time.perf_counter() - start
    ordered = sorted(latencies_ms)

    def percentile(fraction):
        if not ordered:
            return 0.0
        return ordered[min(len(ordered) - 1, int((len(ordered) - 1) * fraction))]

    return {
        "python": platform.python_version(),
        "os": platform.platform(),
        "cpu_count": os.cpu_count(),
        "calls": count,
        "configuration": "sequential; generated synthetic records; transcript processing + policy audit",
        "total_seconds": elapsed,
        "average_latency_ms": statistics.mean(latencies_ms) if latencies_ms else 0.0,
        "p50_ms": percentile(0.50),
        "p95_ms": percentile(0.95),
        "p99_ms": percentile(0.99),
        "throughput_calls_per_second": count / elapsed if elapsed else 0.0,
        "processed_calls": count - errors,
        "violations_found": violations_found,
        "informational_events": informational_events,
        "errors": errors,
    }
