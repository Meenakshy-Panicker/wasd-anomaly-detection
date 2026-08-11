# WASD Dataset — Official Sources & Structure

Researched: 2026-08-11. No dataset files have been downloaded — this document is research/planning only.

## What "WASD" is

**Wireless Anomaly Signal Dataset (WASD)** — "An Open Dataset for Wireless Cellular Spectrum Monitoring and Anomaly Detection." Published as an IEEE Access paper (2024), DOI `10.1109/ACCESS.2024.3521946`, authors Kim et al.

Combines **real-world LTE/5G signals** measured in a fixed urban scenario across **19 LTE/5G bands** with **synthetic anomalies (tone, chirp, pulse)** injected/overlaid for detection + localization tasks. Labels are bounding boxes (time-frequency regions), and each box carries an Interference-to-Signal Ratio (ISR) value.

## Official sources

| Source | URL | Role |
|---|---|---|
| Paper (IEEE Access) | https://ieeexplore.ieee.org/document/10813361/ | Primary citation; abstract accessible, full text paywalled (fetch returned no body — likely subscriber-gated) |
| GitHub repo | https://github.com/BK3536/WASD | Official code, loader notebooks, visualization script, LICENSE, links to full dataset (Google Drive, 16 chunks) |
| IEEE DataPort | https://ieee-dataport.org/open-access/wasd-wireless-anomaly-signal-dataset | "Open Access" mirror described as providing IQ and spectrograms "in small sized files" (band/part-selectable); requires free IEEE DataPort account login to download |
| REMI Open Lab dataset hub | https://remilab.ai/wasd/ and https://remilab.ai/wasd/wasd-open-dataset/ | Lab's own documentation/interactive viewer page for the dataset; contact `byungkwan.kim@cnu.ac.kr` |
| Google Drive (via GitHub README) | linked from https://github.com/BK3536/WASD | Full dataset split into 16 numbered chunks; chunk sizes not individually documented in the README |

All of the above are official (author/lab-published or IEEE's own hosting) — no unofficial mirrors were used.

**License**: GitHub repo's `LICENSE` file (fetched directly) is **GPL-3.0** (GNU General Public License v3, 29 June 2007). Note this covers the repo; verify whether the dataset itself (as opposed to the code) carries the same license or a separate data-use term when we actually register/download.

## Download mechanisms

| Source | Selective download? | Auth required? | Notes |
|---|---|---|---|
| IEEE DataPort | **Yes, confirmed for raw IQ** — files are named per-band, per-part, e.g. `36_LTE_1_part_1_of_10.zip` (4.89 GB) and `51_5G_1_part_1_of_10.zip`. Individual band+part zips can be downloaded without pulling the whole dataset. | Free IEEE DataPort account (no IEEE membership needed) | Page copy says it provides "separated I/Q and spectrograms in small sized files" — the spectrogram side of this claim (band-level split) was **not directly confirmed** by inspecting an actual file listing; needs verification by logging in before relying on it for planning. |
| GitHub → Google Drive (16 chunks) | **No** — chunks are not documented as aligned to bands; described as the "fully compressed" complete dataset split only for upload-size reasons. | Google account (public link) | Best for "get everything," not for selective acquisition. |

## File organization (from the GitHub README + loader notebook)

```
Dataset/
├── IQ data.zip
│   └── <band_name>/              e.g. "36_LTE", "51_5G"
│       ├── bin/
│       │   └── IQ_<timestamp>.bin      # raw interleaved I/Q, int32 real + int32 imag
│       └── IQ_<timestamp>.json         # calibration metadata (iq_level_offset, reference_level, for dBm conversion)
└── npy data.zip
    ├── Abnormal/
    │   ├── Abnormal_spectrogram.npy    # shape (-1, 400, 400), dtype uint16
    │   └── label/Spectrum_label.csv    # bounding boxes + ISR per box; multiple boxes/sample possible
    └── Normal/
        └── Normal_spectrogram.npy      # shape (-1, 400, 400), dtype uint16
```

Confirmed directly from the official loader notebook (`WASD_data_loader.ipynb`): spectrogram arrays are **`(N, 400, 400)`, `uint16`**. This is a hard fact we can use to compute exact storage math (see `data_acquisition_plan.md`), not a guess.

STFT parameters used to generate the provided spectrograms (from `wasd_basic_visualization.py` / its manifest):

- FFT size (NFFT): 2048
- Window: Hann, length 1024
- Overlap: 75%
- Guard bins removed: 224 per edge (spectrum cropped to 1600 of 2048 bins → visible ±24.00 MHz of a ±30.72 MHz full window)

Note: the visualization script's "default max samples: 262,144" is a **plotting subsample limit** for the demo script, not a documented raw-IQ file length — we deliberately did not use it to estimate true per-capture IQ file size (see `data_acquisition_plan.md` for why).

## What IS documented

- Total sample count: **85,500 spectrogram samples = 19 bands × 4,500 samples/band** (uniform per-band count, explicitly stated).
- Spectrogram array shape/dtype: **(400, 400), uint16** (confirmed from loader code — lets us compute exact spectrogram storage size).
- Total bounding-box/label count: **~140,000** (labels can exceed sample count since one sample can have multiple anomaly boxes).
- Anomaly types: **tone, chirp, pulse** (confirmed from the visualization script's class mapping: tone=0, chirp=1, pulse=2).
- Each label row carries **ISR (Interference-to-Signal Ratio)** — confirmed present in `Spectrum_label.csv`, but its numeric range/distribution across the dataset is **not published** anywhere we found; only inspectable after downloading actual label files.
- IQ data type: interleaved **int32** I and Q (confirmed from loader code).
- License: GPL-3.0 (confirmed, repo LICENSE file).

## What is NOT documented (do not invent)

- **No aggregate total dataset size in GB/TB is published anywhere** — not in the README, not in the two dataset landing pages, not in the abstract we could access. The only real, directly-observed file-size data point is a single IEEE DataPort listing: `36_LTE_1_part_1_of_10.zip` = **4.89 GB** (band `36_LTE`, part 1 of 10). This implies (not confirms) that one band's compressed raw IQ could be on the order of ~49 GB if the other 9 parts are similar size — but we have no confirmation the other 9 parts, or any of the other 18 bands, are the same size. Treat any full-dataset IQ total as an unverified extrapolation, not fact.
- Per-band spectrogram *file* split — the GitHub bundle's directory tree shows spectrograms as **two single monolithic arrays** (`Abnormal_spectrogram.npy`, `Normal_spectrogram.npy`) covering (presumably) all 19 bands together, not one file per band. IEEE DataPort's page copy claims per-band/small-file splitting for spectrograms too, but this was not confirmed by inspecting an actual per-band spectrogram file listing (login required). **Action item before any download: log into IEEE DataPort and check whether spectrogram files are actually split by band.**
- Per-anomaly-class (tone/chirp/pulse) file-level split — **not available**. The dataset only separates files at the Normal/Abnormal level; tone/chirp/pulse is a label field inside `Spectrum_label.csv`, not a separate downloadable file. You cannot selectively download "only tone anomalies" — you'd download an Abnormal set and filter by label after the fact.
- Per-ISR file-level split — **not available**, same reasoning as above (ISR is a per-box label field, not a file-selection axis).
- IQ capture duration / true sample count per `.bin` file, and the actual IQ sampling rate — **not documented** in any source we found (paper full text was inaccessible). Do not assume a sample rate for storage math.
- Whether the dataset itself (not just the repo code) carries a distinct data-use license.

## Open action items (verification, not download)

1. Log into IEEE DataPort (free account) and inspect the actual file listing to confirm/deny per-band splitting of spectrogram `.npy` files, before finalizing which profile can rely on band-selective spectrogram downloads.
2. Obtain full-text access to the IEEE Access paper (10.1109/ACCESS.2024.3521946) if possible, to get the true IQ sample rate/duration and the documented ISR range — would sharpen the acquisition plan considerably.
3. Confirm the list of all 19 band identifiers (we've only directly observed two: `36_LTE`, `51_5G`, from example filenames).
