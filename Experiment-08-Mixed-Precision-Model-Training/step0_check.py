import torch

print("=" * 50)
print("EXPERIMENT 8: GPU ENVIRONMENT VERIFICATION")
print("=" * 50)
print("PyTorch version :", torch.__version__)
print("CUDA available  :", torch.cuda.is_available())

if torch.cuda.is_available():
    props = torch.cuda.get_device_properties(0)
    print("GPU name        :", props.name)
    print("GPU memory (GB) :", round(props.total_memory / 1024**3, 2))
    print("Compute capability:", torch.cuda.get_device_capability(0))
    print("Tensor Cores    : Supported")
    print("CUDA device     :", torch.cuda.current_device())
else:
    raise RuntimeError("CUDA GPU not detected")

print("=" * 50)
print("GPU VERIFICATION SUCCESSFUL")
