# Architecture

```text
data input
  ├─ NumPy arrays
  ├─ CSV / TSV / JSON / NPZ
  └─ optional Excel reader
        ↓
VariableSpec (scientific meaning, units, center, range)
        ↓
recommend_style + choose_projection
        ↓
one of five template modules
  ├─ maps
  ├─ sections
  ├─ stats
  ├─ simulation
  └─ threed
        ↓
FigureRecipe + Matplotlib Figure
        ↓
audit_figure → export_publication
        ↓
PDF / SVG / PNG + provenance JSON
```

## Design choices

1. The scientific meaning is explicit. `VariableSpec` prevents color selection from depending only on the numerical range.
2. The first release is deliberately lightweight. NumPy and Matplotlib are required; Cartopy, pandas, PyVista/VTK and GPU renderers are integration layers.
3. A function returns `(figure, axes, recipe)`. Users keep full Matplotlib control while export retains an auditable machine-readable recipe.
4. The embedded database preserves the five categories, ten templates, twelve variable rules and blocking checks extracted from the supplied workbook.

## Next recommended layers

- Cartopy-backed projection factory, GeoPandas/vector layers and DEM tile readers.
- xarray/netCDF/Zarr readers with coordinate and unit inference.
- PyVista/VTK volume rendering and headless rendering tests.
- CVD simulation, grayscale score, label collision detection and layout optimization.
- Natural-language planning that only emits validated `FigureRecipe` objects.
- Journal profiles for Nature/Science/Cell size, typography and export constraints.

