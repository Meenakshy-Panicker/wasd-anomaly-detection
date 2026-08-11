# Reproducibility

## Two-machine setup

This project spans two machines:

- **Mac** — dev/analysis/docs.
- **Acer** — GPU compute. See [`machine_audit_acer.md`](machine_audit_acer.md) for its exact hardware/software profile and [`environment_acer.md`](environment_acer.md) for its exact package versions.

## Reproducing the Acer environment on another machine

1. Install Python (version pinned in [`environment_acer.md`](environment_acer.md)), preferably via conda/miniconda.
2. Create the environment from [`../environment.yml`](../environment.yml) (or [`../requirements-gpu.txt`](../requirements-gpu.txt) if using plain pip/venv):
   ```
   conda env create -f environment.yml
   ```
3. Copy [`../.env.example`](../.env.example) to `.env` and fill in machine-specific absolute paths for data/cache/checkpoints/results. Never commit `.env`.
4. Verify GPU access with `python scripts/verify_gpu.py` — this must show real tensor allocation and matmul on the GPU, not just `torch.cuda.is_available() == True`.
5. Run `pytest -q` to confirm the environment imports cleanly.

## What "reproducible" means here

- No dataset paths, checkpoints, or absolute filesystem paths are hard-coded in source — everything machine-specific goes through `.env` / `configs/machines/*.yaml`.
- Package versions are pinned and recorded, not left to "latest".
- The exact CUDA/driver/PyTorch combination that was verified working is documented per-machine (not assumed to transfer to a different GPU/driver).
