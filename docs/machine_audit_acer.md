# Machine Audit — Acer (Compute/GPU Node)

Audit date: 2026-08-11

Role in project: **COMPUTE / GPU machine** (two-machine WASD workflow: Mac = dev/analysis, Acer = GPU compute)

## Hardware

| Item | Value |
|---|---|
| Laptop model | Acer Aspire A515-57G |
| BIOS | Insyde Corp. V1.33 (09/06/2026) |
| CPU | 12th Gen Intel(R) Core(TM) i5-1240P |
| CPU cores / threads | 12 cores / 16 logical processors |
| CPU max clock (reported) | 1700 MHz base (P-core boost higher, not captured by WMI) |
| System RAM (installed) | 16,088 MB (~15.7 GiB) |
| System RAM (available at audit time) | 2,622 MB free — **machine was under memory pressure during audit; re-check before running memory-heavy jobs** |
| Physical disk | NVMe Micron_2450_MTFDKBA512TFK, 476.94 GB |
| Disk volumes | `C:` 237.21 GB total / 127.61 GB free; `D:` 237.83 GB total / 198.52 GB free |

## GPU

| Item | Value |
|---|---|
| GPU vendor | NVIDIA (discrete) + Intel (integrated, not used for compute) |
| GPU model | NVIDIA GeForce RTX 2050 (laptop) |
| GPU VRAM | 4096 MiB (4 GB) — confirmed via `nvidia-smi` |
| Integrated GPU | Intel(R) Iris(R) Xe Graphics (not relevant to CUDA workloads) |
| NVIDIA driver version | 516.40 (WDDM) |
| Max CUDA version supported by driver | 11.7 (per `nvidia-smi`) |
| `nvidia-smi` works | Yes |
| CUDA toolkit (`nvcc`) installed | No — not found. Not required; PyTorch ships its own CUDA runtime, but the **driver's max-supported CUDA (11.7) caps which prebuilt PyTorch CUDA wheel we can use** (see Phase 6 note below). |

**Flag for Phase 6:** driver 516.40 / CUDA 11.7 is dated (this driver line is from ~2022). Modern PyTorch wheels are commonly built against CUDA 12.1/12.4/12.6. We will need to either (a) install a PyTorch build targeting CUDA 11.8 (last major line compatible with this driver), or (b) update the NVIDIA driver before installing PyTorch — to be decided in Phase 6, not done yet.

**Flag on VRAM:** 4 GB VRAM is small for spectrogram/CV-style models. Batch size, model width, and STFT resolution choices in later phases should be budgeted against this ceiling.

## OS

| Item | Value |
|---|---|
| OS | Microsoft Windows 11 Home |
| Version | 10.0.26200 (Build 26200) |
| Architecture | 64-bit |
| Shell | PowerShell (primary) |
| WSL | Not installed (`wsl --status` → "Windows Subsystem for Linux is not installed") |

Note: this machine is native Windows, not Linux/WSL. Commands in the original spec (`lscpu`, `free -h`, `lsblk`, `uname -a`) don't apply directly; Windows-native equivalents were used instead (`Get-CimInstance Win32_Processor`, `systeminfo`, `Get-CimInstance Win32_LogicalDisk`/`Win32_DiskDrive`). This should be accounted for in later environment/reproducibility docs.

## Toolchain

| Tool | Status |
|---|---|
| Python | **Not installed.** `python`/`python3`/`py` all resolve to the Windows Store install-stub alias, not a real interpreter. Must be installed before Phase 5. |
| conda | Not installed |
| micromamba | Not installed |
| git | Installed — `git version 2.55.0.windows.2` |
| GitHub CLI (`gh`) | **Not installed** — cannot check GitHub auth status or list repos via CLI yet. |

## Raw command reference

Commands run (Windows-native equivalents of the requested Linux commands):
- `systeminfo`
- `Get-CimInstance Win32_Processor / Win32_ComputerSystem / Win32_BIOS / Win32_OperatingSystem`
- `Get-CimInstance Win32_LogicalDisk` (volumes), `Win32_DiskDrive` (physical disks)
- `Get-CimInstance Win32_VideoController`
- `nvidia-smi`
- `nvcc --version`
- `python --version` / `python3 --version` / `py --version`
- `conda --version` / `micromamba --version`
- `git --version` / `gh --version`
- `wsl --status`

## Open items before proceeding

1. Python must be installed (Phase 5).
2. GitHub CLI (`gh`) is not installed — needed to verify repo existence per Phase 2 (or user confirms manually).
3. NVIDIA driver/CUDA compatibility decision needed before installing PyTorch (Phase 6).
4. Available RAM was low (2.6 GB free) at audit time — re-check before any heavy compute job.
