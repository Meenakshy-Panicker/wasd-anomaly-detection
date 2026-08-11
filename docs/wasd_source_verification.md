# WASD Source Verification

Verified: 2026-08-11. This is a verification pass on top of [`data_sources.md`](data_sources.md) — nothing downloaded.

## Access method used

- **Claude in Chrome** (would use your existing logged-in browser sessions) was **not connected** in this session — tried and got "extension is not reachable."
- The sandboxed Claude Browser tool **timed out** on IEEE DataPort (likely due to that site's login wall / bot handling).
- Fell back to unauthenticated `WebFetch` against public pages only. IEEE DataPort's own page explicitly shows a **"LOGIN TO ACCESS DATASET FILES"** banner — the complete per-file listing is confirmed to be behind authentication that I could not get past. See "Blocked — needs your action" below.

## 1. Band list — CONFIRMED (public source, no login needed)

Found on the public REMI Lab interactive viewer page (https://remilab.ai/wasd/viewer-large/), which lists band selectors by these exact identifiers. This is the first time we've seen the complete list (previously only `36_LTE` and `51_5G` were known from example filenames).

| # | band_id | technology | evidence |
|---|---|---|---|
| 1 | 27_LTE_1 | LTE | remilab.ai viewer band selector |
| 2 | 31_LTE_1 | LTE | remilab.ai viewer band selector |
| 3 | 36_LTE_1 | LTE | remilab.ai viewer band selector (also matches the one confirmed IEEE DataPort file: `36_LTE_1_part_1_of_10.zip`) |
| 4 | 36_LTE_2 | LTE | remilab.ai viewer band selector |
| 5 | 38_LTE_1 | LTE | remilab.ai viewer band selector |
| 6 | 38_LTE_2 | LTE | remilab.ai viewer band selector |
| 7 | 38_LTE_3 | LTE | remilab.ai viewer band selector |
| 8 | 42_LTE_1 | LTE | remilab.ai viewer band selector |
| 9 | 42_LTE_2 | LTE | remilab.ai viewer band selector |
| 10 | 47_LTE_1 | LTE | remilab.ai viewer band selector |
| 11 | 47_LTE_3 | LTE | remilab.ai viewer band selector (note: no `47_LTE_2` was shown — not invented, genuinely absent from the list) |
| 12 | 47_LTE_4 | LTE | remilab.ai viewer band selector |
| 13 | 51_5G_1 | 5G | remilab.ai viewer band selector |
| 14 | 51_5G_2 | 5G | remilab.ai viewer band selector |
| 15 | 51_5G_3 | 5G | remilab.ai viewer band selector |
| 16 | 51_5G_4 | 5G | remilab.ai viewer band selector |
| 17 | 51_5G_5 | 5G | remilab.ai viewer band selector |
| 18 | 51_5G_6 | 5G | remilab.ai viewer band selector |
| 19 | 51_5G_7 | 5G | remilab.ai viewer band selector |

Total: 12 LTE + 7 5G = **19 bands**, matching the documented "19 bands x 4,500 samples" figure. This cross-check (independent source agreeing with the sample-count math) makes the list reasonably trustworthy, though it was extracted via an AI summary of the viewer page rather than read directly by us pixel-for-pixel — treat as high-confidence, not 100% certain, until cross-checked once you're logged into IEEE DataPort.

**Per-band fields the task asked for (available_IQ, available_spectrogram, number_of_parts, exact file size) — NOT available for all 19 bands.** We only have this for 2 of 19:

| band_id | available_IQ | available_spectrogram | number_of_parts | file naming pattern | approx size |
|---|---|---|---|---|---|
| 36_LTE_1 | Yes (confirmed) | Not confirmed per-band (see §2) | 10 (confirmed: "part_1_of_10") | `36_LTE_1_part_1_of_10.zip` | 4.89 GB (part 1 only; other 9 parts unconfirmed) |
| 51_5G_1 | Yes (filename observed in demo script: `51_5G_1_part_1_of_10.zip`) | Not confirmed per-band | 10 (assumed same pattern, not directly confirmed) | `51_5G_1_part_1_of_10.zip` | Not confirmed (filename only, no size shown) |
| all other 17 bands | **Not documented** — no file listing seen | **Not documented** | **Not documented** | Presumed same `{band_id}_part_N_of_10.zip` pattern by analogy, **not confirmed** | **Not documented** |

## 2. Spectrogram organization — UNRESOLVED, blocked by login

This is the critical question the task called out, and we could not resolve it with certainty:

- **A. Separately by band?** — Partially suggested but not confirmed for downloads. The public interactive viewer (remilab.ai) lets you browse spectrograms *by band*, which proves the underlying data is organized/indexed by band somewhere. But that's a viewer/browsing capability, not proof that IEEE DataPort exposes separate downloadable spectrogram archive files per band.
- **B. Monolithic only?** — The GitHub repo's own directory tree (confirmed earlier, `data_sources.md`) shows exactly two files: `Abnormal_spectrogram.npy` and `Normal_spectrogram.npy`, with no per-band split visible in that structure. This is real evidence *for* "monolithic," at least for the GitHub/Google-Drive distribution.
- **C. Other organization?** — Not ruled out.

**We cannot tell you which of A/B/C is true for IEEE DataPort specifically**, because the page requires login to show its full file list, and we could not get past that wall (see below). The one file we could see without logging in (`36_LTE_1_part_1_of_10.zip`) is an IQ file, not a spectrogram file, so it doesn't answer this question either way.

### Blocked — needs your action

To resolve this, **you** need to do one of the following (we will not ask you for credentials):

1. **Log into IEEE DataPort yourself** (free account, https://ieee-dataport.org) and open the WASD dataset page. Look at the full file list and tell us: are there separate spectrogram/`.npy`-related zip files per band (e.g. something like `36_LTE_1_spectrograms.zip`), or is there only one combined spectrogram archive for the whole dataset? A screenshot or copy-pasted file list would resolve this immediately.
2. **Reconnect Claude in Chrome** (Chrome extension, https://chromewebstore.google.com/detail/fcoeoabgfenejglbffodgkkbkcdhcgfn — sign into the extension's side panel with the same account as this app) so that if you're already logged into IEEE DataPort in your regular Chrome, we can read the page through your existing session. We still would not see or handle your password — just the resulting page content.

## 3. Annotations — CONFIRMED (mostly)

| Item | Status | Evidence |
|---|---|---|
| Format | **CSV, not COCO JSON.** Confirmed negative — no COCO JSON format exists anywhere in the official repo, loader notebooks, or dataset pages we could access. | GitHub loader notebook + IEEE DataPort page + web search all consistently describe `Spectrum_label.csv` as the only label format |
| Class names | tone, chirp, pulse | `wasd_basic_visualization.py` (fetched directly): explicit mapping `tone=0, chirp=1, pulse=2`; remilab.ai viewer confirms same three classes with color coding (green=tone, amber=chirp, red=pulse) |
| Class IDs | 0=tone, 1=chirp, 2=pulse | Same source as above |
| Bounding box format | `[x, y, w, h]` (top-left + width/height style) | remilab.ai viewer page description of overlay boxes |
| Relationship to bands | Each label row is tied to a specific spectrogram sample, which belongs to a specific band's `Abnormal_spectrogram.npy`/`Normal_spectrogram.npy` collection — but the CSV's actual column list (does it include an explicit `band` column, or is band only inferable from which array the row's index falls into?) is **not confirmed** — the loader notebook only showed a `filename` column in its `df.head()` preview, not the full column list. | `WASD_data_loader.ipynb` (partial), NOT fully confirmed |
| Included with spectrogram downloads? | Appears to be — GitHub structure nests `label/Spectrum_label.csv` inside the same `npy data.zip`/`Abnormal/` folder as `Abnormal_spectrogram.npy` | GitHub README directory tree |
| Separately downloadable? | Not documented as a standalone download option distinct from the npy bundle | — |

## 4. Metadata — CONFIRMED vs NOT DOCUMENTED

### CONFIRMED

| Field | Value / status | Source |
|---|---|---|
| Band | Yes, available (at minimum via which per-band folder/array the sample came from) | GitHub directory structure |
| Anomaly class | tone / chirp / pulse, IDs 0/1/2 | `wasd_basic_visualization.py` |
| ISR | Present per bounding box in `Spectrum_label.csv` (also referred to as "SNR level" on the remilab.ai viewer page — likely the same underlying metric described inconsistently across pages, not confirmed to be literally two different fields) | IEEE DataPort page description + remilab.ai viewer |
| IQ dimensions/dtype | Interleaved I/Q, `int32` real + `int32` imag | `WASD_data_loader.ipynb` |
| Spectrogram dimensions/dtype | `(N, 400, 400)`, `uint16` | `WASD_data_loader.ipynb` (code-level, high confidence) |
| Center frequency | Recorded as metadata per sample (GHz) | remilab.ai viewer page field list |
| Bandwidth | Recorded as metadata per sample (MHz) | remilab.ai viewer page field list |
| Sampling rate | **Field exists** in the metadata schema (MS/s) — but see caveat below, we do not have a confirmed *value* | remilab.ai viewer page field list |
| STFT/spectrogram resolution | Frames x visible bins, frequency resolution (kHz/bin), temporal resolution (µs/frame) — fields exist; the NFFT=2048/window=1024/75% overlap/224 guard-bin values from `wasd_basic_visualization.py` are the concrete numbers we have for how the *provided* spectrograms were generated | `wasd_basic_visualization.py` + its manifest |

### NOT DOCUMENTED (do not treat as fact)

- **Actual numeric sampling rate** of the real captured IQ data. The remilab.ai page confirms a "sampling rate" field exists in the metadata schema, but no value was shown. A sample rate of **1,300,000 Hz** and duration of **1.0 s** do appear in `WASD_abnormal_signal_generation.ipynb` — but that notebook is generating *synthetic* anomaly overlay signals for demonstration purposes, not describing the real measured dataset's acquisition parameters. **Do not conflate the two** — this is explicitly called out because it would be an easy mistake.
- IQ capture duration for real (non-synthetic) captures.
- Exact `Spectrum_label.csv` column list beyond `filename` (bbox coordinates and ISR are described in prose by IEEE DataPort's page, but we haven't seen the literal column headers).
- Whether "ISR" and "SNR level" (two different terms seen on two different pages) are the same field or genuinely different fields.
- Per-sample unique sample ID field — not explicitly confirmed as its own column (may just be filename-derived).

## Summary: what changed since `data_sources.md`

- Full 19-band list is now known (was previously only 2 example bands).
- Annotation format is now definitively CSV, not COCO JSON (was previously assumed/inferred).
- A richer metadata field list is now known (center frequency, bandwidth, sampling-rate field, STFT resolution fields) — though most values, not just field names, remain undocumented.
- The spectrogram band-organization question (the task's most critical ask) remains **unresolved** — needs your manual login or a reconnected Claude in Chrome session.
