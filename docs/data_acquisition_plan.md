# WASD Data Acquisition Plan — Acer

Status: **planning only — nothing downloaded**. See [`data_sources.md`](data_sources.md) for source citations and what is/isn't officially documented.

## Available storage (confirmed live, 2026-08-11)

| Location | Purpose | Free space |
|---|---|---|
| `D:\wasd-data\raw` | raw dataset | 198.52 GB free on `D:` (shared across all `D:\wasd-data\*` subfolders — see below) |
| `D:\wasd-data\cache` | processed/cache (generated STFTs etc.) | same `D:` volume |
| `D:\wasd-data\checkpoints` | model checkpoints | same `D:` volume |
| `D:\wasd-data\runs` | experiment outputs | same `D:` volume |
| `D:\wasd-data\tmp` | scratch | same `D:` volume |

**Important**: `raw`, `cache`, `checkpoints`, `runs`, and `tmp` are all subfolders of the same `D:` partition, not separate disks — 198.52 GB is the *total* ceiling shared by the dataset **and** every cache/checkpoint/run this project will ever produce on this machine. A "Profile C target ≤150 GB" for raw data alone would leave under 50 GB for everything else, which is tight once STFT caches and checkpoints exist. This plan treats 150 GB as a soft ceiling and recommends staying meaningfully under it for raw data specifically (see Profile C).

## The one hard number we have for raw IQ size

The only directly-observed file size is `36_LTE_1_part_1_of_10.zip` = **4.89 GB** on IEEE DataPort (band `36_LTE`, part 1 of 10 parts). We do not know if the other 9 parts of that band, or any part of the other 18 bands, are the same size — but if they are roughly comparable, **one band's full compressed raw IQ is on the order of ~49 GB**, and the full 19-band raw IQ set would be on the order of several hundred GB to ~1 TB. This is an extrapolation from a single data point, not a confirmed total — flagged accordingly everywhere it's used below.

## The one hard number we have for spectrogram size (computed, not guessed)

The loader notebook confirms spectrogram arrays are shape `(N, 400, 400)`, dtype `uint16`. That's an exact, computable size:

```
400 x 400 pixels x 2 bytes (uint16) = 320,000 bytes/sample
4,500 samples/band x 320,000 bytes = 1,440,000,000 bytes ≈ 1.44 GB/band (uncompressed .npy, Normal+Abnormal combined)
19 bands x 1.44 GB/band = 27.36 GB for ALL 19 bands' full spectrogram data (uncompressed)
```

This computed 27.36 GB figure is small relative to our 198 GB budget — the constraint on Profiles A/B is less "does it fit" and more "can we actually download only part of it" (see the per-band-split spectrogram question flagged in `data_sources.md` — **unverified**, must be checked on IEEE DataPort before committing to a band-selective spectrogram download).

Label CSVs (`Spectrum_label.csv`, ~140,000 bounding-box rows across the whole dataset) are plain text and negligible in size relative to image/IQ data — expected to be low tens of MB at most for the *entire* dataset's labels, not a meaningful factor in any profile's budget.

## Stage progression (data-efficiency priority, per research direction)

1. **Stage 1 — existing spectrograms only.** Baseline + cross-band evaluation using the dataset's pre-computed `.npy` spectrograms. No IQ needed. Fully covered by Profiles A and B.
2. **Stage 2 — selected raw IQ.** Regenerate STFTs at alternative resolutions from real IQ, to run the actual multi-resolution experiment. Needs a real (if small) IQ sample — first touched at Profile B (prototype scale), properly powered at Profile C (full-band scale).
3. **Stage 3 — raw IQ + STFT fusion.** Explicitly **not committed to**. Profile C happens to leave 2 full bands of raw IQ available, which *could* support fusion experiments later without further downloads, but no fusion-specific caching/storage plan is being made now, per the research direction's own "possible later extension" framing.

We avoid storing redundant copies by generating alternative-resolution STFTs from IQ **on demand into `D:\wasd-data\cache`**, not by re-downloading or duplicating the base dataset.

## Profile A — Development (target ≤5 GB)

| Field | Value |
|---|---|
| Bands | A small number of bands only (exact identities TBD — only `36_LTE` and `51_5G` are confirmed band names from observed example filenames; full 19-band list needs to be pulled from the actual DataPort listing before picking specific bands) |
| LTE/5G coverage | At least one LTE band and one 5G band, for basic loader/format coverage of both technologies — not for any generalization claim |
| Tone/Chirp/Pulse coverage | Whatever appears in the Abnormal set for the selected bands — not guaranteed to include all three types at usable counts; this profile is not meant to support anomaly-class-level conclusions |
| ISR coverage | Whatever ISR values occur naturally in the selected bands' labels; not controlled or guaranteed representative |
| Normal/abnormal data | Both included (both are needed even for loader/pipeline testing) |
| Raw IQ vs spectrogram | **Spectrograms only.** Even a single IQ zip part (4.89 GB) would consume the entire budget; no IQ fits meaningfully at this scale. |
| Number of samples | ~3 bands' worth ≈ 13,500 spectrograms (if 3 bands selected) |
| Estimated storage | ~3 x 1.44 GB ≈ **4.3 GB** (computed), leaving headroom under the 5 GB target for labels |
| Experiments supported | Dataset loader development, annotation/label parsing validation, spectrogram visualization, unit tests, sanity-checking the STFT parameters against provided ground truth |
| Limitations | Too few bands/samples for any real detection or cross-band claim; purely an engineering/dev subset. No IQ means no STFT *regeneration* testing yet — only validation against the dataset's existing spectrograms. |

## Profile B — Pilot (target ≤20 GB)

Two components, sized to fit under budget while still touching Stage 2:

| Field | Value |
|---|---|
| Bands (spectrograms) | 10 of the 19 bands (exact list TBD pending full band-name listing), chosen to cover a spread of frequencies for a genuine (if partial) cross-band pilot |
| Bands (raw IQ) | 1 band, 1 part only (~4.89 GB, the one confirmed real file size) — pipeline-prototyping scale, not a statistically powered sample |
| LTE/5G coverage | Mix of LTE and 5G bands among the 10 selected |
| Tone/Chirp/Pulse coverage | All three types expected to appear across 10 bands' worth of Abnormal data, but exact per-class counts unknown until labels are inspected |
| ISR coverage | Natural distribution within the 10 selected bands; not controlled |
| Normal/abnormal data | Both included |
| Raw IQ vs spectrogram | Both — spectrograms for the 10-band baseline/cross-band pilot, one partial IQ file to prototype the multi-resolution STFT regeneration code path |
| Number of samples | 10 bands x 4,500 = 45,000 spectrograms; IQ sample count from the 1 partial file unknown (file duration undocumented) |
| Estimated storage | 10 x 1.44 GB (spectrograms) = 14.4 GB + 4.89 GB (1 IQ part) ≈ **19.3 GB** (under the 20 GB target) |
| Experiments supported | Preliminary baseline classifier training/eval; initial cross-band experiment across the 10 included bands (not all 19); a *pipeline* proof-of-concept for multi-resolution STFT regeneration on one partial IQ file — not a statistically meaningful multi-resolution result |
| Limitations | Only 10/19 bands present — any cross-band claim is bounded to this subset, not the full dataset. The single partial IQ file is nowhere near enough for a real multi-resolution experiment; treat any numbers from it as pipeline validation only, not a reportable result. |

**Trade-off called out explicitly**: fitting under 20 GB means choosing between full 19-band spectrogram coverage (27.36 GB, ~7 GB over target) and adding any raw IQ at all. This plan chooses partial band coverage (10/19) specifically to leave room for a small IQ sample, because the research direction and this profile's stated purpose both call for starting Stage 2 work at pilot scale. If full band coverage matters more than early IQ access, the alternative is 19 bands of spectrograms only (~27.36 GB, modestly over target, zero IQ) — flagging this as a real choice for you to make, not deciding it silently.

## Profile C — Research (target ≤150 GB, soft ceiling — see storage note above)

| Field | Value |
|---|---|
| Bands (spectrograms) | All 19 bands, full Normal+Abnormal |
| Bands (raw IQ) | 2 full bands (all ~10 parts each) — recommend one LTE band and one 5G band for technology diversity (e.g. `36_LTE` and `51_5G`, the two we have confirmed evidence of as real band identifiers — final pick pending full band list) |
| LTE/5G coverage | All 19 bands for spectrogram-based work; 1 LTE + 1 5G band for IQ-based work |
| Tone/Chirp/Pulse coverage | All types, full counts, across all 19 bands (spectrogram side) |
| ISR coverage | Full natural ISR distribution across all 19 bands' labels |
| Normal/abnormal data | Both, fully included |
| Raw IQ vs spectrogram | Both — full spectrogram coverage for real cross-band generalization experiments; full IQ for 2 bands for genuine (properly powered) multi-resolution experiments |
| Number of samples | 85,500 spectrograms (all bands) + full IQ captures for 2 bands (~9,000 spectrogram-equivalent samples' worth of source IQ, i.e. 4,500/band x 2) |
| Estimated storage | Spectrograms: 27.36 GB (computed) + Raw IQ: ~49 GB/band (extrapolated from the one confirmed 4.89 GB x 10-part observation) x 2 bands ≈ 97.8 GB → **total ≈ 125 GB** |
| Experiments supported | Scientifically meaningful cross-band generalization evaluation (all 19 bands available); genuine multi-resolution experiment on the 2 full-IQ bands with real statistical power (full 4,500-sample-per-band counts); groundwork for later IQ+STFT fusion on those same 2 bands, without further downloads, if that extension is pursued |
| Limitations | Raw IQ — and therefore multi-resolution/fusion work — is limited to 2 of 19 bands; the other 17 bands are spectrogram-only. Full-dataset raw IQ (all 19 bands, extrapolated ~900 GB+) does **not** fit on this machine's 198 GB free space at all, regardless of profile — would require external storage or a different machine if ever needed. |

**Storage headroom check**: ~125 GB of raw data leaves ~73 GB of the 198.52 GB free `D:` volume for `cache/` (regenerated STFTs at alternative resolutions), `checkpoints/`, `runs/`, and `tmp/` combined. This is intentionally conservative versus the nominal "≤150 GB" target — going all the way to 150 GB of raw data would leave under 50 GB for everything else this project produces, which is risky headroom on a single-disk machine already showing signs of RAM pressure (see `machine_audit_acer.md`).

## Summary table

| Profile | Approx GB | Purpose | Bands | IQ? | Spectrogram? | Experiments |
|---|---|---|---|---|---|---|
| A — Development | ~4.3 GB | Loader dev, label validation, viz, unit tests | ~3 of 19 | No | Yes | None scientific — engineering/dev only |
| B — Pilot | ~19.3 GB | Preliminary baseline + cross-band + multi-res pipeline prototype | 10 of 19 (spectrograms), 1 partial band (IQ) | Yes (1 partial file, prototype-only) | Yes | Preliminary baseline, partial cross-band, IQ pipeline proof-of-concept |
| C — Research | ~125 GB | Scientifically meaningful final experiments | 19 of 19 (spectrograms), 2 of 19 full (IQ) | Yes (2 full bands) | Yes (all 19) | Full cross-band generalization; genuine multi-resolution on 2 bands; fusion groundwork (not pursued yet) |

## What this plan deliberately does NOT do

- Does not claim any subset is "statistically sufficient" without the reasoning shown above (sample counts, band coverage, and what's excluded are stated per profile).
- Does not commit to the raw IQ + STFT fusion extension — Profile C happens to leave the raw material for it, nothing more.
- Does not download anything. No files exist yet under `D:\wasd-data\raw` (confirmed empty at time of writing).
- Does not invent a total dataset size — every GB figure above is either directly observed (the 4.89 GB IEEE DataPort listing) or computed from a documented, code-confirmed array shape/dtype (the 1.44 GB/band spectrogram figure), with extrapolations clearly labeled as such.
