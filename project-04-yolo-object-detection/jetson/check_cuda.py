import torch
print("PyTorch:", torch.__version__)
print("CUDA available:", torch.cuda.is_available())
if torch.cuda.is_available():
    print("GPU:", torch.cuda.get_device_name(0))
    print("CUDA build:", torch.version.cuda)
    print("GPU tensor:", torch.ones(1, device="cuda"))
