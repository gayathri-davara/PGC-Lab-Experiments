# Experiment 5: Neural Network Layers in CUDA

## 1. Overview

This experiment implements basic neural network layers using **CUDA C/C++** to demonstrate GPU-based parallel computation.

The project performs matrix multiplication with bias addition, applies activation functions (ReLU and Sigmoid), and executes a neural network forward pass. It also compares CPU and GPU execution times to evaluate the performance improvement achieved through GPU acceleration.

## 2. Objectives

- Implement neural network operations using CUDA.
- Perform matrix multiplication with bias addition.
- Implement ReLU and Sigmoid activation functions.
- Execute a neural network forward pass on the GPU.
- Compare CPU and GPU computation times.
- Verify the correctness of GPU results against CPU results.
- Measure GPU speedup for kernel-only and end-to-end execution.

## 3. Hardware and Software Requirements

### Hardware

| Component | Configuration |
|---|---|
| GPU | NVIDIA GeForce RTX 5060 Ti |
| GPU Architecture | sm_120 |
| System | Windows PC |

### Software

| Software | Version |
|---|---|
| Operating System | Windows |
| CUDA Toolkit | 13.4 |
| CUDA Compiler (NVCC) | 13.4.92 |
| Programming Language | CUDA C/C++ |
| Compiler | NVIDIA NVCC |

## 4. Neural Network Architecture

The experiment uses a simple neural network forward-pass structure.

```text
       INPUT LAYER
        256 x 128
            |
            v
    MATRIX MULTIPLICATION
       + BIAS ADDITION
            |
            v
      HIDDEN LAYER
        256 x 64
            |
            v
       ACTIVATION
          ReLU
            |
            v
       OUTPUT LAYER
        256 x 10
            |
            v
       FINAL OUTPUT
```

### Layer Dimensions

| Layer | Dimensions |
|---|---|
| Input | 256 x 128 |
| Hidden Layer | 256 x 64 |
| Output | 256 x 10 |

## 5. CUDA Operations Implemented

### 5.1 Matrix Multiplication with Bias

- Performs matrix multiplication using CUDA.
- Adds bias values to the computed results.
- Uses GPU parallelism to process matrix elements.

### 5.2 ReLU Activation Function

ReLU (Rectified Linear Unit) converts negative values to zero while retaining positive values.

Formula:

`f(x) = max(0, x)`

### 5.3 Sigmoid Activation Function

The Sigmoid function converts input values into a range between 0 and 1.

Formula:

`f(x) = 1 / (1 + e^(-x))`

### 5.4 Forward Pass

- Executes the neural network computation.
- Processes input through the hidden and output layers.
- Produces the final output values.

## 6. Compilation and Execution

### Step 1: Check CUDA Compiler

```powershell
nvcc --version
```

### Step 2: Compile the CUDA Program

```powershell
nvcc -arch=sm_120 -O2 neural_network.cu -o neural_network.exe
```

### Step 3: Execute the Program

```powershell
neural_network.exe
```

## 7. Execution Results

The program successfully detected the NVIDIA GeForce RTX 5060 Ti GPU.

### Individual CUDA Kernel Testing

| CUDA Operation | Result |
|---|---|
| Matrix Multiplication + Bias | PASSED |
| ReLU | PASSED |
| Sigmoid | PASSED |

### Forward-Pass Dimensions

| Layer | Dimensions |
|---|---|
| Input | 256 x 128 |
| Hidden Layer | 256 x 64 |
| Output | 256 x 10 |

All individual kernel tests passed successfully.

## 8. CPU vs GPU Performance Comparison

The experiment measures CPU computation time, GPU kernel-only execution time, and GPU end-to-end execution time.

### Benchmark Results

| Metric | Execution Time |
|---|---:|
| Average CPU Compute Time | 0.682095 ms |
| Average GPU Kernel-Only Time | 0.0255756 ms |
| Average GPU End-to-End Time | 0.113475 ms |

### Speedup Results

| Comparison | Speedup |
|---|---:|
| CPU vs GPU Kernel-Only | 26.67x |
| CPU vs GPU End-to-End | 6.01x |

### Performance Analysis

- GPU kernel-only execution achieved approximately **26.67x speedup** compared with CPU computation.
- GPU end-to-end execution achieved approximately **6.01x speedup**.
- Kernel-only time measures GPU kernel execution.
- End-to-end time includes additional GPU execution overhead.

The results demonstrate the performance benefits of GPU parallel processing for the tested workload.

## 9. Correctness Verification

The CPU and GPU outputs were compared to verify computational correctness.

| Validation Metric | Result |
|---|---|
| Maximum Absolute Output Difference | 0.000000 |
| CPU and GPU Output Comparison | MATCH |
| Numerical Validation | Within Tolerance |

The CPU and GPU outputs matched within the specified tolerance, confirming the correctness of the implementation for the tested input.

## 10. Project Structure

```text
Neural-Network-Layers-in-CUDA/
│
├── neural_network.cu
│
└── screenshots/
    ├── 01_cuda_environment.png
    └── 02_neural_network_execution.png
```

### File Description

| File | Description |
|---|---|
| neural_network.cu | CUDA implementation of neural network operations |
| 01_cuda_environment.png | CUDA compiler version screenshot |
| 02_neural_network_execution.png | Program execution and benchmark results |

## 11. Screenshots

### CUDA Environment

Displays the installed NVIDIA CUDA compiler and its version.

![CUDA Environment](screenshots/01_cuda_environment.png)

### Neural Network Execution

Displays GPU detection, successful kernel tests, forward-pass dimensions, CPU/GPU execution timings, speedup and output verification.

![Neural Network Execution](screenshots/02_neural_network_execution.png)

## 12. Conclusion

The experiment successfully implemented neural network operations using CUDA.

Matrix multiplication with bias addition, ReLU and Sigmoid activation functions were tested successfully. The forward pass was executed using the NVIDIA GeForce RTX 5060 Ti GPU.

The CPU and GPU outputs matched with a maximum absolute difference of 0.000000. Performance evaluation showed approximately 26.67x kernel-only speedup and 6.01x end-to-end speedup.

Thus, the experiment demonstrates how CUDA-based parallel processing can accelerate neural network computations while maintaining output correctness.

## 13. Repository

**GitHub Repository:**  
https://github.com/gayathri-davara/Neural-Network-Layers-in-CUDA
