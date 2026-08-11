# Changelog

## Unreleased

- Initialized repository structure (`docs/`, `scripts/`, `artifacts/`, `configs/machines/`).
- Audited Acer (Aspire A515-57G) as the GPU compute machine: 12th Gen Intel i5-1240P (12C/16T), 16 GB RAM, NVIDIA RTX 2050 (4 GB VRAM, driver 516.40 / CUDA 11.7), single 512 GB NVMe. See `docs/machine_audit_acer.md`.
- Defined machine-specific storage layout (`D:\wasd-data\{raw,cache,checkpoints,runs,tmp}`) — no dataset downloaded yet. See `docs/storage_layout_acer.md`.
- Added `.gitignore`, `.env.example`, and `configs/machines/acer_gpu.yaml` to keep large/dataset-derived artifacts and secrets out of version control.
- Installed Miniconda (conda 26.5.3) and created the `wasd-gpu` conda environment (Python 3.11.15) via conda-forge.
- Installed PyTorch 2.7.1+cu118 / torchvision 0.22.1+cu118 (CUDA 11.8 build, matched to this machine's driver 516.40 which tops out at CUDA 11.7) plus numpy, scipy, pandas, matplotlib, scikit-learn, PyYAML, pytest, tqdm, psutil. See `docs/environment_acer.md`, `environment.yml`, `requirements-gpu.txt`.
- Verified real GPU tensor allocation + matmul via `scripts/verify_gpu.py` (not just `torch.cuda.is_available()`). Result saved to `artifacts/gpu_verification.txt`.
- No model training, dataset downloads, or STFT generation performed yet.
