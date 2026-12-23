# PGC Lab Experiments

A consolidated collection of Parallel and GPU Computing laboratory experiments, implementations, benchmarks, performance analysis, and experimental results.

## Experiments

| No. | Experiment | Main Focus |
|---|---|---|
| 01 | Matrix Multiplication | Sequential, OpenMP, MPI and CUDA implementations |
| 02 | Multithreaded Programming | Pthreads, OpenMP, synchronization and performance |
| 03 | Cache Coherence and NUMA | MSI, MESI, MOESI, false sharing and NUMA |
| 04 | Synchronization Mechanisms | Race conditions, mutex-style protection, atomic operations, barriers and semaphores |
| 05 | Neural Network Layers in CUDA | Matrix operations, activation functions and forward propagation |
| 06 | CUDA Memory Optimization | Memory coalescing, shared memory and matrix transpose |
| 07 | Profiling and GPU Utilization | GPU workload profiling and baseline/optimized performance analysis |
| 08 | Mixed Precision Model Training | FP32 versus Automatic Mixed Precision using PyTorch |
| 09 | GPU Dataset Processing | CPU/GPU processing and dataset-size performance comparison |
| 10 | Parallel Sorting | CUDA Bitonic Sort, NVIDIA Thrust and CPU sorting |

## Technologies and Tools

- C and C++
- CUDA C/C++
- Python
- OpenMP
- POSIX Threads (Pthreads)
- MPI
- PyTorch
- NVIDIA CUDA Toolkit and NVCC
- NVIDIA Nsight Systems
- NVIDIA GPU monitoring utilities
- Linux and Windows development environments

## Repository Structure

```text
PGC-Lab-Experiments/
|
|-- Experiment-01-Matrix-Multiplication/
|-- Experiment-02-Multithreaded-Programming/
|-- Experiment-03-Cache-Coherence-NUMA/
|-- Experiment-04-Synchronization-Mechanisms/
|-- Experiment-05-Neural-Network-Layers-CUDA/
|-- Experiment-06-CUDA-Memory-Optimization/
|-- Experiment-07-Profiling-GPU-Utilization/
|-- Experiment-08-Mixed-Precision-Model-Training/
|-- Experiment-09-GPU-Dataset-Processing/
|-- Experiment-10-Parallel-Sorting/
|
|-- README.md
```

Each experiment folder contains its own implementation files, documentation, results, graphs, and screenshots where applicable.

## How to Use

1. Clone this repository.
2. Open the folder of the experiment you want to execute.
3. Read its individual `README.md`.
4. Install the required compiler, libraries, frameworks and tools.
5. Follow the experiment-specific build and execution instructions.
6. Refer to the results and screenshots for experimental observations.

## Important Notes

- Requirements and execution commands vary between experiments.
- CUDA experiments require a compatible NVIDIA GPU and CUDA environment.
- MPI, OpenMP and Pthreads experiments require their respective development environments.
- Mixed precision training requires PyTorch and a supported CUDA environment.
- Dataset files and generated profiling artifacts may have separate storage requirements.

## Purpose

This repository provides an organized record of practical work in parallel programming, GPU computing, memory optimization, synchronization, performance profiling, and GPU-accelerated applications.

---

**Repository:** PGC Lab Experiments  
**Category:** Parallel and GPU Computing
