"""Smoke tests that the wasd-gpu environment is set up correctly.

These only check that the environment is usable - they do not touch
the dataset, train anything, or generate spectrograms.
"""

import importlib

import pytest

REQUIRED_MODULES = [
    "numpy",
    "scipy",
    "pandas",
    "matplotlib",
    "sklearn",
    "yaml",
    "torch",
    "torchvision",
    "pytest",
    "tqdm",
    "psutil",
]


@pytest.mark.parametrize("module_name", REQUIRED_MODULES)
def test_import(module_name: str) -> None:
    importlib.import_module(module_name)


def test_torch_cuda_available() -> None:
    import torch

    assert torch.cuda.is_available(), "CUDA is not available to PyTorch"


def test_torch_cuda_tensor_roundtrip() -> None:
    import torch

    x = torch.ones(8, 8, device="cuda")
    y = (x * 2).sum().item()
    assert y == 128.0
