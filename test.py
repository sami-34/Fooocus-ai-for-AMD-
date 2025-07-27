# import torch

# # Skip CUDA and MPS checks, since they don't exist under torch-directml
# try:
#     device = torch.device("dml")
#     x = torch.tensor([1.0, 2.0], device=device)
#     print("Tensor on DirectML:", x)
#     print("Multiplied:", x * 2)
# except Exception as e:
#     print("DirectML failed with error:", e)
import torch
import torch_directml

dml = torch_directml.device()
print("DirectML device:", dml)

x = torch.tensor([1.0, 2.0], device=dml)
print(x.device)
