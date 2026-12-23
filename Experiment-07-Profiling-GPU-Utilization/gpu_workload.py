"""
Experiment 7: Profiling and GPU Utilization
Baseline: pageable host memory, blocking copies, default stream.
Optimized: pinned host memory, two CUDA streams, double buffering.
"""
import argparse
import math
import time

import torch


def make_weights(n):
    g = torch.Generator().manual_seed(1)
    return (torch.randn(n, n, generator=g) / math.sqrt(n)).cuda()


def make_host_batches(rows, cols, pinned, unique=4):
    """Create a small reusable pool of host batches."""
    g = torch.Generator().manual_seed(0)
    batches = []
    for _ in range(unique):
        t = torch.randn(rows, cols, generator=g)
        batches.append(t.pin_memory() if pinned else t)
    return batches


def compute(x, w, reps):
    """GPU work for one batch: GEMM, element-wise operations, reduction."""
    y = x
    for _ in range(reps):
        y = y @ w
        y = torch.relu(y)
        y = y.mul_(0.5).add_(1.0)
    return y.sum(dim=1)


def run_baseline(host, w, reps, nbatches):
    results = []
    for i in range(nbatches):
        x = host[i % len(host)].cuda()
        r = compute(x, w, reps)
        results.append(r.cpu())
    torch.cuda.synchronize()
    return torch.stack(results)


def run_optimized(host, w, reps, nbatches):
    rows, cols = host[0].shape
    copy_s = torch.cuda.Stream()
    comp_s = torch.cuda.Stream()

    # Two device buffers allow copy of batch i+1 while batch i is computed.
    buf = [torch.empty(rows, cols, device="cuda") for _ in range(2)]
    copied = [torch.cuda.Event() for _ in range(2)]
    freed = [torch.cuda.Event() for _ in range(2)]
    out_host = torch.empty(nbatches, rows, pin_memory=True)

    torch.cuda.synchronize()
    for event in freed:
        event.record(comp_s)

    def issue_copy(i):
        k = i % 2
        copy_s.wait_event(freed[k])
        with torch.cuda.stream(copy_s):
            buf[k].copy_(host[i % len(host)], non_blocking=True)
            copied[k].record(copy_s)

    issue_copy(0)
    for i in range(nbatches):
        k = i % 2
        if i + 1 < nbatches:
            issue_copy(i + 1)
        comp_s.wait_event(copied[k])
        with torch.cuda.stream(comp_s):
            result = compute(buf[k], w, reps)
            out_host[i].copy_(result, non_blocking=True)
            freed[k].record(comp_s)

    torch.cuda.synchronize()
    return out_host


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--mode", choices=["baseline", "optimized"], required=True)
    parser.add_argument("--batches", type=int, default=200)
    parser.add_argument("--rows", type=int, default=16384)
    parser.add_argument("--cols", type=int, default=1024)
    parser.add_argument("--reps", type=int, default=3)
    parser.add_argument("--profile", action="store_true")
    parser.add_argument("--profile-batches", type=int, default=10)
    args = parser.parse_args()

    if not torch.cuda.is_available():
        raise SystemExit("CUDA GPU not available - check driver / PyTorch build.")

    pinned = args.mode == "optimized"
    run_fn = run_optimized if pinned else run_baseline
    host = make_host_batches(args.rows, args.cols, pinned)
    weights = make_weights(args.cols)

    print(f"GPU             : {torch.cuda.get_device_name(0)}")
    print(f"Mode            : {args.mode}")
    print(f"Batch size      : {args.rows * args.cols * 4 / 1e6:.1f} MB")
    print(f"Batches         : {args.batches}")
    print(f"Repetitions     : {args.reps}")

    # Warm-up CUDA initialization, cuBLAS and allocator.
    run_fn(host, weights, args.reps, 3)
    torch.cuda.synchronize()

    start = time.perf_counter()
    result = run_fn(host, weights, args.reps, args.batches)
    torch.cuda.synchronize()
    elapsed = time.perf_counter() - start

    print(f"Total time      : {elapsed:.3f} s")
    print(f"Per batch       : {elapsed / args.batches * 1000:.2f} ms")
    print(f"Throughput      : {args.batches / elapsed:.1f} batches/s")
    print(f"Checksum        : {result.double().sum().item():.6e}")

    if args.profile:
        from torch.profiler import profile, ProfilerActivity

        with profile(
            activities=[ProfilerActivity.CPU, ProfilerActivity.CUDA]
        ) as prof:
            run_fn(host, weights, args.reps, args.profile_batches)
            torch.cuda.synchronize()

        trace_name = f"trace_{args.mode}.json"
        prof.export_chrome_trace(trace_name)
        print(f"\nTrace saved     : {trace_name}")
        for sort_key in ("cuda_time_total", "device_time_total"):
            try:
                print(prof.key_averages().table(sort_by=sort_key, row_limit=10))
                break
            except Exception:
                continue


if __name__ == "__main__":
    main()
