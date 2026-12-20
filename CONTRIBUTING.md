# Contributing

Start from the current `main` branch, create a focused branch, and describe the
user-visible change and its validation in a pull request. See
[installation](docs/installation.md) for the development environment.

Run `python -m pytest -q` and, for changes affecting scientific results or
rendering, `python scripts/run_real_examples.py --case all`. Unit tests do not
require API credentials. Inspect the maps as well as the JSON outputs.

Preserve the responsibility boundaries: the planner interprets intent,
the anomaly analyser detects statistical structure, the palette selector
chooses colours, the range optimiser maps values, and the renderer draws the
figure. Add evidence for any change that affects scientific interpretation.
Keep original grids, masks, units, slices and provenance intact. Rendering
patches must pass the allowlist schema; scientific changes require a new run.

Do not commit keys, uploads, local sessions, generated caches, or unreviewed
third-party resources. Preserve resource-specific notices. No project-wide
open-source licence has been selected; contributors should resolve permissions
with the maintainers before external redistribution.
