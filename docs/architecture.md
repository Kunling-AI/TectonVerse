# Architecture and scientific responsibilities

```mermaid
flowchart TD
  A[NetCDF + user request] --> B[AI planner: TaskSpec]
  B --> C[Explicit variable, depth/time and map coverage]
  C --> D[Unchanged analysis grid]
  D --> E[Quality checks + MAD/connected regions]
  E --> F[PaletteSelector: compatibility and source evidence]
  F --> G[CIELAB quality + diversity selection]
  E --> H[RangeOptimizer: one shared numeric mapping]
  G --> I[Candidate generator]
  H --> I
  I --> J[RenderOptimizer: display grid, contours, coastlines, colourbar]
  J --> K[Three maps + manifests + decision trace]
  K --> L[Candidate selection]
  L --> M[Validated rendering revision + version history + rollback]
  L --> N[Explicit scientific refinement: new analysis/candidates]
```

`app.py` calls the reusable workflow/controller modules. The planner returns data,
not executable plotting code. `PaletteSelector` and its quality/diversity layer
choose colour sequences; `RangeOptimizer` maps values to their positions.
`anomaly_regions.py` computes robust statistical extremes and connected regions.
`RenderOptimizer` creates a separate display grid and draws the figure using
`SCIENTIFIC_PAPER_STYLE_V03`. Contours are computed from the original analysis grid.

The conversation layer translates requests into the rendering allowlist, checks
types/ranges and preserves history. It cannot silently replace the scientific
field, slice, analysis, thresholds or palette ranking. Scientific refinement is
a distinct workflow. Manual range changes are explicit and record clipping counts.

The presentation website in `website/` is a separate JavaScript build. Netlify
hosts its static output; the Python/GMT application runs on Streamlit Cloud or
a compatible container host. The static site does not execute the scientific backend.
