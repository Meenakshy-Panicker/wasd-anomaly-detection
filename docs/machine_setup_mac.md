# Machine Setup — Mac (Development Node)

Setup date: 2026-08-11

Role in project: **DEVELOPMENT machine** (two-machine WASD workflow: Mac = dev/analysis/docs, Acer = GPU compute — see [`machine_audit_acer.md`](machine_audit_acer.md)).

**Status: GitHub sync verified. No ML environment installed, no dataset present, no GPU experiment performed on this machine.**

## Hardware

| Item | Value |
|---|---|
| Model | MacBook Air (Apple Silicon) |
| CPU/SoC | Apple M3 |
| GPU | Apple M3 integrated GPU, 10 cores, Metal 4 |
| GPU vendor | Apple (no NVIDIA hardware, no CUDA) |
| OS | macOS 26.2 (Build 25C56), Darwin 25.2.0, arm64 |
| Disk (data volume) | 228 GiB total, ~27 GiB free at time of writing |

## MPS usage

This machine has **no CUDA-capable GPU**. Any local GPU acceleration would go
through PyTorch's `mps` backend (Metal Performance Shaders), not `cuda`. As of
this writing:

- No ML environment (PyTorch or otherwise) is installed on this machine yet.
- No `mps` tensor operation has been run.
- `configs/machines/mac_m3.yaml` sets `device: mps` as a *hint* for future
  code to prefer `mps` when selecting a device on this machine, with CPU as
  the fallback — this is configuration only, not a claim that it has been
  exercised.

## Local development limitations

- **No CUDA / no discrete GPU.** Training runs comparable in scale to what
  the Acer can do are not feasible here.
- **`mps` is not a drop-in replacement for `cuda`.** Some PyTorch ops fall
  back to CPU or are unsupported on `mps`; numerical behavior can differ
  slightly from CUDA. Anything validated as "working" on this Mac should not
  be assumed to be correctness- or performance-equivalent to the Acer.
- **Limited disk (~27 GiB free).** This machine cannot hold the full WASD
  dataset or large generated caches. It is only intended to hold small
  smoke-test slices (see `default_dataset_scale: smoke_test` in
  `configs/machines/mac_m3.yaml`).
- **No dataset present.** Per current task scope, the WASD dataset has not
  been downloaded to this machine and should not be until explicitly
  requested.

## Relationship with the Acer GPU machine

- The **Acer** (`configs/machines/acer_gpu.yaml`, see
  [`machine_audit_acer.md`](machine_audit_acer.md) and
  [`environment_acer.md`](environment_acer.md)) is the compute node: it holds
  the full dataset, runs STFT/cache generation at scale, trains models, and
  produces experiment outputs.
- The **Mac** is the development node: code is written, reviewed, and
  smoke-tested here against small data slices before being run at scale on
  the Acer.
- Machine-specific absolute paths never appear in code on either machine —
  both read `WASD_DATA_ROOT`, `WASD_CACHE_ROOT`, `WASD_CHECKPOINT_ROOT`, and
  `WASD_RESULTS_ROOT` from a local `.env` (see [`../.env.example`](../.env.example)),
  each machine pointing them at its own local layout (see
  [`storage_layout_acer.md`](storage_layout_acer.md) for the Acer's layout;
  no dataset/cache/checkpoint directories exist on the Mac yet).

## How GitHub synchronizes the two machines

Both machines clone/push to the same GitHub repository,
[`Meenakshy-Panicker/wasd-anomaly-detection`](https://github.com/Meenakshy-Panicker/wasd-anomaly-detection)
(`origin`, branch `main`). Only source code, configs, and docs are versioned;
`.gitignore` excludes datasets, IQ files, spectrogram/STFT caches, model
checkpoints, experiment run outputs, `.env`, and any file matching
`*credentials*`/`*secret*`/`*.key`/`*.pem` (see [`../.gitignore`](../.gitignore)) —
so large or machine-specific artifacts never flow through git; only code and
documentation do. Each machine keeps its own out-of-repo data layout, wired
up locally via `.env`.

On this Mac: cloned via HTTPS (`git clone https://github.com/Meenakshy-Panicker/wasd-anomaly-detection.git`),
remote verified with `git remote -v`, `git branch`, `git status`, and a
`git pull` (already up to date, clean working tree post-clone). Push access
is exercised by this commit itself (see `CHANGELOG.md` / git log for the
resulting commit).

## What should run on Mac

- Writing and reviewing source code, configs, and docs.
- Unit tests that don't require the dataset or a GPU (e.g. coordinate
  transform tests, split-determinism tests) — once that code exists.
- Smoke tests against small/synthetic or tiny sampled data slices.
- Prototyping STFT/transform logic on toy inputs before running it at scale
  on the Acer.

## What should run on Acer

- Downloading and storing the WASD dataset.
- Generating STFT/spectrogram caches at full scale.
- Model training and hyperparameter/ablation sweeps.
- All 9 required experiments (in-domain, unseen-band, LTE→5G, 5G→LTE,
  ISR-wise, per-class AP, resolution ablation, fusion ablation, compute-cost
  benchmarking) once the pipeline exists.
- Anything requiring CUDA or the full dataset/disk footprint.
