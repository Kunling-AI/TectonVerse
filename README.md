# TectonVerse

**From a scientific question to three comparable, traceable geoscience maps.**

[Project website](https://tectonverse.netlify.app/) ·
[Interactive AI app](https://tectonverse-ai.streamlit.app/) ·
[Reviewer guide](docs/reviewer_guide.md) · [Installation](docs/installation.md)

TectonVerse connects natural-language task planning with deterministic analysis,
scientific colour selection and PyGMT rendering of two-dimensional **NetCDF
geoscience grids**. The current examples cover NOAA sea-surface temperature and
temperature anomalies, and EarthScope absolute S-wave velocity and velocity
perturbations. This repository contains the backend, Streamlit app, complete
palette records, five real-data subsets, tests, and the presentation website source.

## What the current implementation does

- Inspect a NetCDF file and select a variable, available depth/time and scientific focus.
- Detect robust statistical extremes and connected high/low regions without changing observations.
- Select three palettes from a validated **102-record registry**: 35 initial
  reference/anchor entries and 67 cpt-city additions. Complete source segments
  and sampled colour paths are retained for the CPT additions.
- Explain compatibility filtering, domain evidence, perceptual checks and candidate diversity.
- Hold the analysis, numeric mapping and non-palette layout fixed across candidates.
- Render contours in source units, readable coastlines, geographic context and colourbars.
- Select a candidate, apply validated visual revisions, retain history and roll back.
- Make explicitly recorded scientific refinements and compare colour ranges before/after.

```mermaid
flowchart LR
  A[NetCDF + scientific request] --> B[TaskSpec and selected 2D field]
  B --> C[Quality checks and anomaly regions]
  C --> D[Palette compatibility and quality]
  C --> E[One shared numeric mapping]
  D --> F[Three PyGMT candidate maps]
  E --> F
  F --> G[Select and revise with history]
```

## Quick start

Install [Miniforge](https://conda-forge.org/download/), then run from a checkout:

```bash
git clone https://github.com/Kunling-AI/TectonVerse.git
cd TectonVerse
conda env create -f environment-dev.yml
conda activate tectonverse-dev
```

For a reproducible first map **without an API key**:

```bash
python scripts/run_real_examples.py --case noaa_sst
```

For natural-language planning in Streamlit, configure your own API key locally:

```bash
export OPENAI_API_KEY="your-own-api-key"
python -m streamlit run app.py
```

`OPENAI_MODEL` optionally selects an available model; the existing prototype
default is retained. The package does not automatically load `.env` files.
Never commit a real key. See [installation](docs/installation.md) for alternatives,
optional readers and environment details, and [deployment](PUBLIC_DEPLOYMENT.md)
for Community Cloud and Docker.

## Five real-data examples

| App family | Example | Variable meaning | Layer |
|---|---|---|---|
| Temperature | Northwest Pacific SST | Absolute temperature, °C | Sea surface, 15 Jun 2023 |
| Temperature | Northwest Pacific SST anomaly | NOAA reference-climatology departure, °C | Sea surface, 15 Jun 2023 |
| Temperature | Warm anomaly east of Japan | Local view of the supplied signed anomaly | Sea surface, 15 Jun 2023 |
| Seismic velocity | FWEA18, East Asia | Absolute vertical S-wave speed, km/s | 100 km |
| Seismic velocity | ASIA2024, Asia | Signed S-wave speed perturbation, % | 110 km |

Sources, processing notes and checksums are in
[`sample_data/real_examples/`](sample_data/real_examples/).
These are observational analyses or observation-constrained models; no artificial
anomalies were added. Older synthetic data remain only for regression/benchmark work.

## Reproduce and inspect

```bash
python -m pytest -q
python scripts/run_real_examples.py --case all
python -m build
```

Each case writes candidate PNGs, CPTs, a manifest, quality-control results and
rendering configuration under `outputs/real_examples/`. Record the exact Git
commit, environment and generated files for a study. Outputs are not committed
by default. See [the reviewer guide](docs/reviewer_guide.md) for what to inspect
and [validation notes](docs/validation.md) for actual checks performed.

## Repository layout

| Location | Responsibility |
|---|---|
| `app.py` | English Streamlit interface |
| `src/tectonverse/ai/` | Task planning and grounded explanations |
| `src/tectonverse/analysis/` | Data checks, robust extremes and connected regions |
| `src/tectonverse/visual/` | Palette Registry, quality, numeric mapping and rendering |
| `src/tectonverse/workflows/` | Orchestration, revision schema, state and provenance |
| `sample_data/real_examples/` | Five sourced reviewer examples |
| `scripts/run_real_examples.py` | API-free case reproduction |
| `tests/` | Scientific and interaction regression tests |
| `website/` | Separate presentation website source and figure assets |

## Scope and interpretation

The Streamlit workflow supports 2D NetCDF maps. Library readers for CSV, HDF5
and VTK remain available with optional dependencies; they are **not** an
end-to-end AI interface for those formats. Sections, 3D AI workflows and arbitrary
generated plotting code are outside the current application.

Statistical extremes are not proof of a physical mechanism. Display resampling
does not add observational resolution. Domain-prior weights are ranking
contributions, not calibrated probabilities. This implementation uses a curated
colour knowledge resource; it does not train new language-model weights.

## Licence, citation and support

No project-wide open-source licence has been selected. See
[licence status](LICENSE_STATUS.md) and [third-party notices](THIRD_PARTY_NOTICES.md)
before reuse or redistribution; code, datasets and colour resources have distinct
provenance. Cite the exact commit using [CITATION.cff](CITATION.cff).
Repository visibility is controlled separately by its owners.

See [CONTRIBUTING.md](CONTRIBUTING.md) for development and
[SECURITY.md](SECURITY.md) for credential handling. Report reproducible bugs with
the commit, environment, dataset source, request and error, without disclosing keys.
