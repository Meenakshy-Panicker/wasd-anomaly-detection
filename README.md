# WASD — Wireless Spectrum Anomaly Detection

Multi-resolution time-frequency spectrum anomaly detection with cross-band
generalization. Raw IQ + STFT fusion is retained as a possible later
extension.

**Status: infrastructure setup only. No experiments have been run yet.**

## Two-machine workflow

This project is developed across two machines with distinct roles:

- **Mac** — development, analysis, documentation, lightweight prototyping.
- **Acer (this repo's GPU node)** — GPU compute, dataset storage, training
  runs, large experiments. See [`docs/machine_audit_acer.md`](docs/machine_audit_acer.md)
  for full hardware/software specs of this machine.

Large artifacts (raw IQ data, generated spectrograms/STFT caches, model
checkpoints, experiment run outputs) are **never** committed to this repo —
see [`docs/storage_layout_acer.md`](docs/storage_layout_acer.md) and
[`.gitignore`](.gitignore). Machine-specific paths are configured via
environment variables — see [`.env.example`](.env.example) and
[`configs/machines/acer_gpu.yaml`](configs/machines/acer_gpu.yaml).

## Docs

- [`docs/machine_audit_acer.md`](docs/machine_audit_acer.md) — hardware/OS/toolchain audit of the Acer compute node
- [`docs/storage_layout_acer.md`](docs/storage_layout_acer.md) — where data/cache/checkpoints/runs live on the Acer
- [`docs/environment_acer.md`](docs/environment_acer.md) — reproducible Python/CUDA/PyTorch environment for the Acer
- [`docs/reproducibility.md`](docs/reproducibility.md) — how to reproduce the environment on a new machine
- [`CHANGELOG.md`](CHANGELOG.md) — project history
