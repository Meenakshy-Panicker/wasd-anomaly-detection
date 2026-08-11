# Environment — Acer (Compute/GPU Node)

Verified working: 2026-08-11

## Machine

| Item | Value |
|---|---|
| OS | Windows 11 Home 10.0.26200 (Build 26200), 64-bit |
| CPU | 12th Gen Intel(R) Core(TM) i5-1240P (12 cores / 16 threads) |
| RAM | 16 GB (16,088 MB installed) |
| GPU | NVIDIA GeForce RTX 2050 (laptop) |
| VRAM | 4 GB |
| NVIDIA driver | 516.40 |
| Max CUDA supported by driver | 11.7 (per `nvidia-smi`) |

## Python / package manager

- Installed via Miniconda3 (conda 26.5.3), using the **conda-forge** channel (avoids the Anaconda default-channel Terms of Service gate).
- Environment name: `wasd-gpu`
- Python: **3.11.15**
- Location: `C:\Users\user\miniconda3\envs\wasd-gpu`

## CUDA / PyTorch

The driver's max-supported CUDA is 11.7, which is older than current default PyTorch wheels (commonly built for CUDA 12.x). To match this machine's driver without requiring a driver update, PyTorch was installed from the **CUDA 11.8** wheel index (last major PyTorch CUDA line compatible with driver 516.40):

```
pip install --index-url https://download.pytorch.org/whl/cu118 torch torchvision
```

Resulting versions:

| Package | Version |
|---|---|
| torch | 2.7.1+cu118 |
| torchvision | 0.22.1+cu118 |

### GPU verification result (`scripts/verify_gpu.py`, full output in `artifacts/gpu_verification.txt`)

```
PyTorch: 2.7.1+cu118
CUDA available: True
CUDA runtime version: 11.8
GPU count: 1
GPU: NVIDIA GeForce RTX 2050
VRAM GB: 4.00

Tensor allocation test: PASSED (two 4096x4096 fp32 tensors allocated on cuda:0)
Matrix multiplication test: PASSED (z = x @ y, shape [4096, 4096], device cuda:0)
Matmul + sync execution time: 11595.52 ms
GPU synchronization test: PASSED (z.sum() = 328257.2188, finite)
```

Note: ~11.6s for this matmul is dominated by first-call CUDA context/cuBLAS initialization overhead (cold start), not steady-state throughput — the machine also had low free RAM (2.6 GB) during the initial hardware audit. This is not a benchmark; it only confirms real GPU computation occurred, not just `torch.cuda.is_available() == True`.

## Full pinned package list (`wasd-gpu` env)

```
colorama==0.4.6
contourpy==1.3.3
cycler==0.12.1
filelock==3.29.0
fonttools==4.63.0
fsspec==2026.4.0
iniconfig==2.3.0
Jinja2==3.1.6
joblib==1.5.3
kiwisolver==1.5.0
MarkupSafe==3.0.3
matplotlib==3.11.1
mpmath==1.3.0
narwhals==2.24.0
networkx==3.6.1
numpy==2.4.4
packaging==26.3
pandas==3.0.5
pillow==12.2.0
pluggy==1.6.0
psutil==7.2.2
Pygments==2.20.0
pyparsing==3.3.2
pytest==9.1.1
python-dateutil==2.9.0.post0
PyYAML==6.0.3
scikit-learn==1.9.0
scipy==1.17.1
six==1.17.0
sympy==1.14.0
threadpoolctl==3.6.0
torch==2.7.1+cu118
torchvision==0.22.1+cu118
tqdm==4.70.0
typing_extensions==4.15.0
tzdata==2026.3
```

See [`../environment.yml`](../environment.yml) and [`../requirements-gpu.txt`](../requirements-gpu.txt) for machine-readable versions of this list.

## Not yet installed (deferred per task scope)

- `h5py`, `zarr`, `pycocotools` — deferred until the actual WASD dataset format is confirmed (task explicitly said not to install detection/dataset-format libraries yet beyond what's needed for this smoke test).
- CUDA toolkit (`nvcc`) — not required; PyTorch's `+cu118` wheel bundles its own CUDA runtime.
- GitHub CLI (`gh`) — not installed; repo management is done via git + GitHub Desktop per user preference.
