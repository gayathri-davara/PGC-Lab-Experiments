"""
Experiment 7: Analyze PyTorch profiler Chrome traces.
Usage:
    python analyze_trace.py trace_baseline.json trace_optimized.json
"""
import collections
import json
import sys

GAP_US = 50
COMPUTE_HINTS = ("gemm", "sgemm", "cutlass", "cublas", "conv", "wmma")


def merge(intervals):
    intervals = sorted(intervals)
    merged = []
    for start, end in intervals:
        if merged and start <= merged[-1][1]:
            merged[-1][1] = max(merged[-1][1], end)
        else:
            merged.append([start, end])
    return merged


def total(intervals):
    return sum(end - start for start, end in intervals)


def overlap(a, b):
    i = j = duration = 0
    while i < len(a) and j < len(b):
        start = max(a[i][0], b[j][0])
        end = min(a[i][1], b[j][1])
        if end > start:
            duration += end - start
        if a[i][1] < b[j][1]:
            i += 1
        else:
            j += 1
    return duration


def classify(kernel_name):
    name = kernel_name.lower()
    return "compute-bound" if any(hint in name for hint in COMPUTE_HINTS) else "memory-bound"


def analyze(path):
    with open(path, encoding="utf-8") as file:
        trace = json.load(file)
    events = trace["traceEvents"] if isinstance(trace, dict) else trace

    kernels = []
    copies = []
    kernel_names = collections.defaultdict(lambda: [0, 0.0])
    copy_names = collections.defaultdict(lambda: [0, 0.0])

    for event in events:
        if event.get("ph") != "X":
            continue
        category = event.get("cat", "")
        start = event.get("ts", 0)
        duration = event.get("dur", 0)
        name = event.get("name", "unknown")

        if category == "kernel":
            kernels.append([start, start + duration])
            kernel_names[name[:60]][0] += 1
            kernel_names[name[:60]][1] += duration
        elif category in ("gpu_memcpy", "gpu_memset"):
            copies.append([start, start + duration])
            copy_names[name[:60]][0] += 1
            copy_names[name[:60]][1] += duration

    if not kernels:
        print(f"{path}: no GPU kernels found in trace")
        return None

    kernels = merge(kernels)
    copies = merge(copies)
    start_time = min(kernels[0][0], copies[0][0] if copies else kernels[0][0])
    end_time = max(kernels[-1][1], copies[-1][1] if copies else kernels[-1][1])
    window = end_time - start_time
    busy = total(kernels)
    gaps = [kernels[i + 1][0] - kernels[i][1] for i in range(len(kernels) - 1)]
    large_gaps = [gap for gap in gaps if gap > GAP_US]

    print("=" * 76)
    print(path)
    print("=" * 76)
    print(f"Profiled window             : {window / 1000:9.2f} ms")
    print(f"Kernel busy time            : {busy / 1000:9.2f} ms")
    print(f"GPU utilization (busy/window): {100 * busy / window:8.1f} %")
    print(f"Copy busy time              : {total(copies) / 1000:9.2f} ms")
    print(f"Copy overlapped with kernel : {overlap(kernels, copies) / 1000:9.2f} ms")
    print(
        f"Idle gaps > {GAP_US} us         : {len(large_gaps):9d} "
        f"(total {sum(large_gaps) / 1000:.2f} ms)"
    )

    print("\nKernels (name-based hint; verify using arithmetic intensity)")
    print(f"{'calls':>6} {'total ms':>10} {'label':<14} name")
    for name, (count, duration) in sorted(
        kernel_names.items(), key=lambda item: -item[1][1]
    ):
        print(f"{count:6d} {duration / 1000:10.2f} {classify(name):<14} {name}")

    print("\nMemory copies")
    print(f"{'calls':>6} {'total ms':>10} name")
    for name, (count, duration) in sorted(
        copy_names.items(), key=lambda item: -item[1][1]
    ):
        print(f"{count:6d} {duration / 1000:10.2f} {name}")
    print()

    return window, busy, total(copies), overlap(kernels, copies), len(large_gaps)


def main():
    if len(sys.argv) < 2:
        raise SystemExit("Usage: python analyze_trace.py trace_*.json")

    rows = []
    for path in sys.argv[1:]:
        result = analyze(path)
        if result:
            rows.append((path, result))

    if len(rows) > 1:
        print("SUMMARY")
        print(f"{'file':<24}{'window ms':>12}{'util %':>9}{'overlap ms':>13}{'gaps':>7}")
        for path, (window, busy, _copy, overlap_time, gap_count) in rows:
            print(
                f"{path:<24}{window / 1000:12.1f}"
                f"{100 * busy / window:9.1f}"
                f"{overlap_time / 1000:13.1f}{gap_count:7d}"
            )


if __name__ == "__main__":
    main()
