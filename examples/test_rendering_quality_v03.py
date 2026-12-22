"""Generate publication-style v0.3 candidates and a before/after comparison."""

from __future__ import annotations

import os
from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parents[1]
OUTPUT_DIR = PROJECT_ROOT / "outputs" / "rendering_quality_v03"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

GMT_USERDIR = OUTPUT_DIR / ".gmt"
GMT_USERDIR.mkdir(parents=True, exist_ok=True)
os.environ.setdefault("GMT_USERDIR", str(GMT_USERDIR))
MPLCONFIGDIR = OUTPUT_DIR / ".matplotlib"
MPLCONFIGDIR.mkdir(parents=True, exist_ok=True)
os.environ.setdefault("MPLCONFIGDIR", str(MPLCONFIGDIR))

import xarray as xr  # noqa: E402

from tectonverse.visual.candidate_generator import generate_palette_candidates  # noqa: E402
from tectonverse.visual.map import plot_map  # noqa: E402
from tectonverse.visual.rendering import (  # noqa: E402
    SCIENTIFIC_PAPER_STYLE_V03,
    create_before_after_comparison,
)


DATA_PATH = PROJECT_ROOT / "sample_data/benchmark_absolute_temperature.nc"
VARIABLE = "temperature"
DEPTH = 100.0
FOCUS = "high_temperature_anomaly"


def _detect_depth_name(data):
    for candidate in ("depth", "depth_km", "z"):
        if candidate in data.coords:
            return candidate
    raise ValueError(f"Depth coordinate not found. Available: {list(data.coords)}")


def main():
    dataset = xr.open_dataset(DATA_PATH)
    try:
        data = dataset[VARIABLE]
        depth_name = _detect_depth_name(data)
        analysis_grid = data.sel({depth_name: DEPTH}, method="nearest").load()
        actual_depth = float(analysis_grid[depth_name].values)
    finally:
        dataset.close()

    result = generate_palette_candidates(
        data=analysis_grid,
        variable_name=VARIABLE,
        variable_type="continuous",
        unit="K",
        focus=FOCUS,
        output_dir=OUTPUT_DIR,
        top_k=3,
        min_anomaly_region_cells=4,
        rendering_config=SCIENTIFIC_PAPER_STYLE_V03,
        figure_title=f"Temperature at {actual_depth:g} km",
        colorbar_label="Temperature (K)",
    )

    # Reproduce the legacy presentation for an honest side-by-side comparison.
    # This uses the same original grid, palette CPT, and scientific range.
    first = result["candidates"][0]
    before_path = OUTPUT_DIR / "before_original_rendering.png"
    plot_map(
        grid=analysis_grid,
        cmap=first["cpt_path"],
        output_path=before_path,
        title=f"Candidate A | {first['palette_name']}",
        colorbar_label="temperature (K)",
        style="cns_like",
        high_anomaly_mask=None,
        low_anomaly_mask=None,
    )
    comparison_path = create_before_after_comparison(
        before_path,
        first["figure_path"],
        OUTPUT_DIR / "before_after_rendering_comparison.png",
    )

    rendering = result["rendering_quality"]
    print("\nGrid separation")
    print("  analysis_grid:", rendering["grid_provenance"]["analysis_grid"])
    print("  render_grid:", rendering["grid_provenance"]["render_grid"])
    print("  analysis shape:", rendering["grid_provenance"]["analysis_shape"])
    print("  render shape:", rendering["grid_provenance"]["render_shape"])
    print("  method:", rendering["grid_provenance"]["resampling"])
    print("  factor:", rendering["grid_provenance"]["resampling_factor"])

    print("\nShared scientific mapping")
    print("  strategy:", result["shared_range"]["range_strategy"])
    print("  display:", result["shared_range"]["display_min"], "to", result["shared_range"]["display_max"])
    print("  breakpoints:", result["shared_range"]["breakpoints"])
    print("  color_positions:", result["shared_range"]["color_positions"])

    print("\nOptimized candidate figures")
    for candidate in result["candidates"]:
        print(
            f"  {candidate['candidate_id']}: {candidate['palette_name']} -> "
            f"{candidate['figure_path']}"
        )

    print("\nRendering configuration:", result["rendering_config_path"])
    print("Manifest:", result["manifest_path"])
    print("Before/after:", comparison_path)


if __name__ == "__main__":
    main()
