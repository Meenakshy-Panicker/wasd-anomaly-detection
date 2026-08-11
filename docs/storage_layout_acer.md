# Machine Storage Layout — Acer (Compute/GPU Node)

## Disk layout (actual, inspected)

This machine has a **single physical NVMe disk** (Micron_2450_MTFDKBA512TFK, 476.94 GB), partitioned into two volumes:

| Volume | Size | Free (at audit time) | Notes |
|---|---|---|---|
| `C:` | 237.21 GB | 127.61 GB | OS + user profile (`C:\Users\user`) |
| `D:` | 237.83 GB | 198.52 GB | General personal storage — already contains `Documents`, `Downloads Old`, `Movies`, `Project` (unrelated ML repos), etc. |

Both volumes are on **DiskNumber 0** — i.e. this is one physical drive split into two partitions, not two separate disks. There is no dedicated `/data`-style volume, so a Linux-style `/data` path was not assumed.

## Chosen layout

Given more free space on `D:` and to keep large/regenerable artifacts out of both the git repo and the user's other personal folders, everything lives under one dedicated parent directory:

| Purpose | Path |
|---|---|
| Source repository | `C:\Users\user\wasd-anomaly-detection\` |
| Raw WASD dataset | `D:\wasd-data\raw\` |
| Processed data / cache | `D:\wasd-data\cache\` |
| Model checkpoints | `D:\wasd-data\checkpoints\` |
| Experiment outputs / logs | `D:\wasd-data\runs\` |
| Temporary/scratch files | `D:\wasd-data\tmp\` |

All five `D:\wasd-data\*` directories have been created and are currently **empty** — no dataset has been downloaded, no STFTs generated, no checkpoints written. This is intentional per the task scope (hardware/environment setup only).

## Rationale

- Kept off `C:` because it has less free space (127.6 GB) and hosts the OS/user profile.
- Kept out of the git repo (`wasd-anomaly-detection\`) entirely — these are large, regenerable, or dataset-derived artifacts that must never be committed. See `.gitignore` and [`../.env.example`](../.env.example).
- Single physical disk means there's no I/O-parallelism benefit to splitting across `C:`/`D:` — the split here is purely organizational (keep large project data isolated from the OS drive and from unrelated personal folders already on `D:`).
- Paths are referenced via environment variables (`WASD_DATA_ROOT`, `WASD_CACHE_ROOT`, `WASD_CHECKPOINT_ROOT`, `WASD_RESULTS_ROOT` — see [`configs/machines/acer_gpu.yaml`](../configs/machines/acer_gpu.yaml) and [`.env.example`](../.env.example)) rather than hard-coded in code, so the Mac dev machine (which won't have this layout) isn't affected.

## Not yet done (out of scope for this task)

- No dataset downloaded into `D:\wasd-data\raw\`
- No cache/STFT files generated into `D:\wasd-data\cache\`
- No checkpoints or run outputs yet
