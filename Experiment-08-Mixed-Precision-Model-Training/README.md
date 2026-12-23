# Experiment 08 – Mixed Precision Model Training (FP32 vs AMP)

## 1. Overview

This experiment investigates the performance benefits of **Automatic Mixed Precision (AMP)** in deep learning model training using PyTorch and CUDA.

Two training approaches are implemented and compared:

- **FP32 (Full Precision):** Model training using 32-bit floating-point operations.
- **AMP (Automatic Mixed Precision):** Uses a combination of lower-precision and full-precision operations to improve computational efficiency and reduce GPU memory consumption.

The experiment uses the MNIST handwritten digit classification dataset and compares training performance, GPU memory consumption, and classification accuracy.

## 2. Objectives

- Understand full-precision model training using FP32.
- Understand Automatic Mixed Precision training.
- Explore CUDA Autocast and GradScaler.
- Compare FP32 and AMP training performance.
- Measure GPU memory consumption.
- Investigate the effect of different batch sizes.
- Evaluate the trade-off between computational efficiency and model accuracy.

## 3. Technologies Used

| Component | Technology |
|---|---|
| Programming Language | Python |
| Deep Learning Framework | PyTorch |
| GPU Computing | NVIDIA CUDA |
| Dataset | MNIST |
| Precision Modes | FP32 and AMP |
| Mixed Precision | Autocast and GradScaler |
| Visualization | Matplotlib |
| Result Storage | CSV |

## 4. Dataset

The experiment uses the **MNIST handwritten digit dataset**.

MNIST consists of grayscale handwritten digit images belonging to ten classes, from 0 to 9.

The dataset is used to train and evaluate a convolutional neural network (CNN).

## 5. Implementation

### Step 1 – GPU Verification

The GPU environment is checked to verify CUDA availability and confirm that PyTorch can access the GPU.

![GPU Verification](screenshots/01_GPU%20verification.png)

### Step 2 – Common Code and Dataset Preparation

Common functions, dataset loading, preprocessing, and model-related components are prepared for both training approaches.

![Common Code and Dataset](screenshots/02_Common%20code%20and%20dataset.png)

### Step 3 – FP32 Training

The CNN model is trained using standard 32-bit floating-point precision.

Training performance and GPU resource consumption are recorded.

![FP32 Training](screenshots/03_FP32_Training.png)

### Step 4 – Automatic Mixed Precision

AMP training is implemented using PyTorch's automatic mixed precision functionality.

**Autocast demonstration:**

![Autocast Demonstration](screenshots/04_A_Autocast_Demonstration.png)

**AMP model training:**

![AMP Training](screenshots/04_B_AMP_Training.png)

AMP uses lower-precision operations where appropriate while retaining full precision for operations that require it.

GradScaler is used to help prevent gradient underflow during mixed-precision training.

### Step 5 – Batch Size Comparison

Different batch sizes are evaluated to understand their effect on training time and GPU memory consumption.

The experiment includes batch-size comparisons across multiple configurations.

![Batch Sweep 32 to 256](screenshots/05_Batch_Sweep_32_256.png)

![Batch Sweep 4096](screenshots/05_Batch_Sweep_4096.png)

![Batch Sweep 512 to 2048](screenshots/05_Batch_Sweep_512_2048.png)

### Step 6 – Performance Comparison

The FP32 and AMP approaches are compared using their recorded training performance and memory consumption.

![Comparison Results](screenshots/06_Comparison_Results.png)

### Step 7 – GPU Monitoring

GPU utilization and memory consumption are monitored during both training approaches.

**FP32 GPU monitoring:**

![FP32 GPU Monitoring](screenshots/07_FP32_GPU_Monitoring.png)

**AMP GPU monitoring:**

![AMP GPU Monitoring](screenshots/08_AMP_GPU_Monitoring.png)

## 6. Experimental Results

### FP32 vs AMP

The recorded experiment produced the following results:

| Metric | FP32 | AMP |
|---|---:|---:|
| Classification Accuracy | 97.59% | 97.41% |
| GPU Memory Reduction | Baseline | Approximately 73.1% lower |

The accuracy difference was approximately **0.18 percentage points** in this run.

AMP significantly reduced GPU memory consumption while maintaining comparable classification accuracy.

### Observations

1. AMP reduced GPU memory consumption compared with FP32.
2. AMP maintained classification accuracy close to the FP32 baseline.
3. Training performance varied depending on the selected batch size.
4. Larger batch sizes increased GPU memory requirements.
5. Mixed precision provides a useful trade-off between computational efficiency, memory consumption, and accuracy.

*Results are specific to the experimental environment and configuration. Performance may vary across GPUs and software versions.*

## 7. Performance Visualization

The experiment generates a comparison chart containing:

- Training time per epoch for FP32 and AMP.
- Peak GPU memory consumption for FP32 and AMP.

The generated chart is saved as `comparison.png`.

![FP32 vs AMP Performance Comparison](comparison.png)

An additional comparison chart is included in the screenshots directory.

![Comparison Chart](screenshots/Comparison_Chart.png)

## 8. Project Structure

```text
Experiment-08-Mixed-Precision-Model-Training/
│
├── data/
│   └── MNIST/
│       └── raw/
│
├── screenshots/
│   ├── 01_GPU verification.png
│   ├── 02_Common code and dataset.png
│   ├── 03_FP32_Training.png
│   ├── 04_A_Autocast_Demonstration.png
│   ├── 04_B_AMP_Training.png
│   ├── 05_Batch_Sweep_32_256.png
│   ├── 05_Batch_Sweep_4096.png
│   ├── 05_Batch_Sweep_512_2048.png
│   ├── 06_Comparison_Results.png
│   ├── 07_FP32_GPU_Monitoring.png
│   ├── 08_AMP_GPU_Monitoring.png
│   └── Comparison_Chart.png
│
├── lab_common.py
├── step0_check.py
├── step2_fp32.py
├── step3_amp.py
├── step3_see_autocast.py
├── step4_batch_sweep.py
├── step5_compare.py
│
├── results.csv
├── comparison.png
├── requirements.txt
├── .gitignore
└── README.md
```

## 9. Installation and Execution

### Prerequisites

- Python 3.x
- PyTorch
- NVIDIA GPU with CUDA support
- Compatible NVIDIA drivers and CUDA-enabled PyTorch installation

### Step 1 – Clone the Repository

```bash
git clone https://github.com/gayathri-davara/PGC-Lab-Experiments.git
cd PGC-Lab-Experiments/Experiment-08-Mixed-Precision-Model-Training
```

### Step 2 – Verify GPU Availability

```bash
python step0_check.py
```

### Step 3 – Run FP32 Training

```bash
python step2_fp32.py
```

### Step 4 – Demonstrate Autocast

```bash
python step3_see_autocast.py
```

### Step 5 – Run AMP Training

```bash
python step3_amp.py
```

### Step 6 – Perform Batch Size Experiments

```bash
python step4_batch_sweep.py
```

### Step 7 – Compare Results

```bash
python step5_compare.py
```

*Note: Run the scripts in the intended workflow order. Install the dependencies specified in `requirements.txt` and configure a compatible PyTorch CUDA environment before execution.*

## 10. Conclusion

This experiment demonstrates how Automatic Mixed Precision can improve deep learning training efficiency.

Compared with full-precision training, AMP achieved a substantial reduction in GPU memory consumption while maintaining nearly equivalent classification accuracy.

The experiment also highlights the importance of batch-size selection and GPU resource monitoring when optimizing deep learning workloads.

**Overall, AMP is an effective technique for improving GPU memory efficiency and enabling more resource-efficient deep learning model training.**
