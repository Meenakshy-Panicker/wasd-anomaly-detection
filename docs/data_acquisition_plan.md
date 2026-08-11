# WASD Data Acquisition Plan — Acer

Status: **planning only — nothing downloaded**. See [`data_sources.md`](data_sources.md) for initial source research and [`wasd_source_verification.md`](wasd_source_verification.md) for the verification pass (band list, annotation format, metadata fields) this plan is now built on.

## Confirmed 19-band list (see `wasd_source_verification.md` §1 for evidence)

**LTE (12):** `27_LTE_1`, `31_LTE_1`, `36_LTE_1`, `36_LTE_2`, `38_LTE_1`, `38_LTE_2`, `38_LTE_3`, `42_LTE_1`, `42_LTE_2`, `47_LTE_1`, `47_LTE_3`, `47_LTE_4`
**5G (7):** `51_5G_1`, `51_5G_2`, `51_5G_3`, `51_5G_4`, `51_5G_5`, `51_5G_6`, `51_5G_7`

## Current research priority: Stage 1 only

Per direction: **Stage 1 = baseline + cross-band generalization using existing spectrograms, all 19 bands if possible.** Raw IQ is explicitly *not* recommended for Stage 1 unless something turns out to require it — none of the profiles below include IQ. (Earlier planning notes touched a small IQ sample for early Stage 2 prototyping; that's deferred, not part of this plan.)

## Available storage (confirmed live via `Get-PSDrive D`, 2026-08-11)

```
Used:  42,210,168,832 bytes  (~39.3 GiB — miniconda/PyTorch env installed on D:'s neighbor C:, this D: usage is pre-existing personal files)
Free:  213,161,074,688 bytes (~198.5 GiB / ~213.2 GB decimal)
```

**Safety margin applied**: we do not plan to use all 198.5 GiB free. Given `D:\wasd-data\{cache,checkpoints,runs,tmp}` will all draw from this same free space later, this plan keeps total Stage-1 spectrogram usage under ~30 GB — under 15% of current free space — leaving the overwhelming majority of the disk untouched for now.

```
available_space        ≈ 198.5 GiB (213.2 GB) free on D:
estimated_dataset_size ≈ 27.36 GB  (all 19 bands, full spectrograms, computed — see below)
estimated_remaining_space ≈ 198.5 GiB - 27.36 GB ≈ 171 GiB free after a full Stage-1 download
```

## Spectrogram size — computed, not guessed

Loader notebook confirms spectrogram arrays are `(N, 400, 400)`, `uint16`:

```
400 x 400 x 2 bytes = 320,000 bytes/sample
4,500 samples/band x 320,000 bytes = 1.44 GB/band (uncompressed .npy)
19 bands x 1.44 GB = 27.36 GB for all 19 bands combined (uncompressed)
```

## The unresolved question this plan depends on

**Whether IEEE DataPort's spectrogram files are split per band, or only available as one monolithic archive, is still unconfirmed** (see `wasd_source_verification.md` §2 — blocked behind an IEEE DataPort login we couldn't get past). This materially changes what "downloading Profile A" looks like in practice:

- **If band-selective spectrogram files exist**: Profile A/B download only the specific bands' `.npy` files needed — small, fast, exactly matches the GB targets below.
- **If only a monolithic archive exists**: getting *any* spectrogram data means downloading the full ~27.36 GB combined file once, then subsetting bands locally into smaller working sets for dev/pilot use. The full 27.36 GB is still small relative to 198.5 GiB free, so this isn't a storage problem — it's a "profile A stops being a small download" problem worth knowing about before you start.

**Recommendation: resolve this one open question (via your IEEE DataPort login, or reconnecting Claude in Chrome) before running any download**, since it determines whether Profile A is a ~4 GB targeted pull or a ~27 GB pull-then-subset.

## Profile A — Development (target ≤5 GB)

| Field | Value |
|---|---|
| Bands | 3 of 19: recommend `36_LTE_1` (confirmed real band with a known IQ file for later cross-reference), `51_5G_1` (confirmed real band), and one more LTE band for technology-balanced dev coverage, e.g. `27_LTE_1` |
| Representation | Spectrograms only (`.npy` + `Spectrum_label.csv`) — no IQ |
| Samples | 3 x 4,500 = 13,500 spectrograms |
| Estimated size | 3 x 1.44 GB ≈ **4.3 GB** *if band-selective download is confirmed available*; otherwise this profile requires the full 27.36 GB pull once, then a local subset step |
| Experiments supported | Loader development, `Spectrum_label.csv` schema validation, spectrogram visualization, unit tests against the confirmed `(400,400) uint16` format |
| Limitations | Not enough bands for any cross-band claim; dev/engineering subset only |

## Profile B — Pilot (target ≤20 GB)

| Field | Value |
|---|---|
| Bands | 14 of 19 (all except 5, chosen to keep both LTE and 5G well represented) — exact 14 to be finalized once band-selective download is confirmed |
| Representation | Spectrograms only — no IQ (per this task's instruction not to pull raw IQ for Stage 1 unless required) |
| Samples | 14 x 4,500 = 63,000 spectrograms |
| Estimated size | 14 x 1.44 GB ≈ **20.16 GB** (essentially at the target; trim to 13 bands ≈ 18.72 GB for headroom) |
| Experiments supported | Preliminary baseline classifier; initial cross-band evaluation across 13-14 of 19 bands |
| Limitations | Not all 19 bands — cross-band claims bounded to the included subset |

## Profile C — All spectrograms (all 19 bands, if independently downloadable by band)

| Field | Value |
|---|---|
| Bands | All 19 (full list above) |
| Representation | Spectrograms only — no IQ |
| Samples | 85,500 (full documented dataset spectrogram count) |
| Estimated size | 27.36 GB (computed, confirmed array shape/dtype) |
| Condition | This profile is exactly what Stage 1 wants ("all 19 bands if possible") and is trivially affordable on this machine (27.36 GB vs. 198.5 GiB free) **regardless** of whether band-selective download works — worst case, it's one ~27 GB download instead of nineteen small ones. So Profile C is realistic either way; the open question only affects *how* you get there, not *whether* you can. |
| Experiments supported | Full, scientifically meaningful cross-band generalization baseline across all 19 bands — exactly Stage 1's stated goal |
| Limitations | Spectrograms only; no raw IQ means no multi-resolution or fusion work yet (deferred to a later Stage 2 plan, not part of this document) |

## Recommended first download

**Profile C is both the smallest meaningful complete download and the one that best matches the stated Stage 1 goal ("all 19 bands if possible").** Since the full spectrogram set is only ~27.36 GB either way (whether pulled as 19 small files or 1 large one), there's little reason to start smaller and re-download later — Profile A/B become mainly useful if band-selective download turns out to be available and you want to iterate on loader code against a couple of bands before pulling everything.

**Still do not download yet** — this is a recommendation for when you're ready, and it still depends on resolving the band-selective-spectrogram-download question first.

## Summary table

| Profile | Approx GB | Purpose | Bands | IQ? | Spectrogram? | Experiments |
|---|---|---|---|---|---|---|
| A — Development | ~4.3 GB (or ~27.36 GB if only monolithic download exists, then subset locally) | Loader dev, label validation, viz, unit tests | 3 of 19 | No | Yes | Engineering/dev only |
| B — Pilot | ~18.7–20.2 GB | Preliminary baseline + partial cross-band | 13–14 of 19 | No | Yes | Preliminary baseline, partial cross-band |
| C — All spectrograms | ~27.36 GB | Full Stage 1: baseline + cross-band generalization | 19 of 19 | No | Yes | Full cross-band generalization baseline |

## Deferred (not part of this plan)

- Raw IQ acquisition for Stage 2 (multi-resolution STFT regeneration) and any Stage 3 fusion work — intentionally out of scope per this task's explicit instruction to not recommend IQ for Stage 1 unless required. See the earlier (superseded) profile design in git history if useful context is needed later.

## What this plan deliberately does NOT do

- Does not claim any subset is "statistically sufficient" without stated reasoning (band count and coverage per profile, above).
- Does not download anything — `D:\wasd-data\raw` confirmed empty.
- Does not invent a total dataset size or per-band spectrogram file existence — the one open question (band-selective spectrogram download) is stated as unresolved, not guessed at.
