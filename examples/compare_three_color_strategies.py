from pathlib import Path

import numpy as np
import pygmt
import xarray as xr

from tectonverse.analysis.anomaly_regions import (
    analyze_anomaly_regions,
)

from tectonverse.visual.range_optimizer import (
    optimize_color_range,
)

from tectonverse.visual.nonuniform_cpt import (
    build_nonuniform_cpt,
)


# ============================================================
# Settings
# ============================================================

DATA_PATH = Path(__file__).resolve().parents[1] / "sample_data/benchmark_absolute_temperature.nc"

VARIABLE = "temperature"

DEPTH = 100

FOCUS = "high_temperature_anomaly"

PALETTE = "batlow"


OUTPUT_DIR = Path(
    "outputs/three_strategy_comparison"
)

OUTPUT_DIR.mkdir(
    parents=True,
    exist_ok=True,
)


# ============================================================
# Coordinate detection
# ============================================================

def detect_coordinate(
    data,
    candidates,
):
    for name in candidates:

        if name in data.coords:
            return name

    raise ValueError(
        "Coordinate not found. "
        f"Candidates: {candidates}. "
        f"Available: {list(data.coords)}"
    )


# ============================================================
# Plot helper
# ============================================================

def plot_grid(
    grid,
    cpt_path,
    output_path,
    title,
    lon_name,
    lat_name,
):
    """
    Draw one comparison map.
    """

    longitudes = np.asarray(
        grid[
            lon_name
        ].values,
        dtype=float,
    )

    latitudes = np.asarray(
        grid[
            lat_name
        ].values,
        dtype=float,
    )

    region = [
        float(
            np.min(longitudes)
        ),
        float(
            np.max(longitudes)
        ),
        float(
            np.min(latitudes)
        ),
        float(
            np.max(latitudes)
        ),
    ]

    fig = pygmt.Figure()

    pygmt.config(
        FONT_TITLE="16p,Helvetica-Bold",
        FONT_LABEL="11p,Helvetica",
        FONT_ANNOT_PRIMARY="10p,Helvetica",
        MAP_FRAME_TYPE="plain",
    )

    fig.grdimage(
        grid=grid,
        region=region,
        projection="M15c",
        cmap=str(
            cpt_path
        ),
        frame=[
            "xaf5f1",
            "yaf5f1",
            f"+t{title}",
        ],
    )

    # Coastlines and national boundaries
    fig.coast(
        region=region,
        projection="M15c",
        shorelines="0.7p,black",
        borders=[
            "1/0.5p,gray40",
        ],
        frame=True,
    )

    # Colorbar
    fig.colorbar(
        cmap=str(
            cpt_path
        ),
        position=(
            "JBC"
            "+w10c/0.4c"
            "+h"
            "+o0c/1.0c"
        ),
        frame=[
            "xaf",
            "x+lTemperature (K)",
        ],
    )

    fig.savefig(
        output_path,
        dpi=300,
    )


# ============================================================
# Load data
# ============================================================

dataset = xr.open_dataset(
    DATA_PATH
)


if VARIABLE not in dataset.data_vars:

    raise ValueError(
        f"Variable '{VARIABLE}' not found."
    )


data = dataset[
    VARIABLE
]


# ============================================================
# Coordinate names
# ============================================================

lon_name = detect_coordinate(
    data,
    [
        "lon",
        "longitude",
        "x",
    ],
)

lat_name = detect_coordinate(
    data,
    [
        "lat",
        "latitude",
        "y",
    ],
)

depth_name = detect_coordinate(
    data,
    [
        "depth",
        "depth_km",
        "z",
    ],
)


# ============================================================
# Select depth
# ============================================================

grid = data.sel(
    {
        depth_name: DEPTH
    },
    method="nearest",
)


actual_depth = float(
    grid[
        depth_name
    ].values
)


values = np.asarray(
    grid.values,
    dtype=float,
)


finite = values[
    np.isfinite(values)
]


data_min = float(
    np.min(finite)
)

data_max = float(
    np.max(finite)
)


# ============================================================
# A.
# Traditional linear full-range CPT
# ============================================================

linear_cpt = (
    OUTPUT_DIR
    / "A_linear_full_range.cpt"
)


pygmt.makecpt(
    cmap=PALETTE,
    series=[
        data_min,
        data_max,
    ],
    continuous=True,
    output=str(
        linear_cpt
    ),
)


# ============================================================
# B.
# Robust focus-aware mapping
#
# Important:
# anomaly_result=None
#
# Therefore this version does NOT know that the extreme
# values belong to spatially coherent anomalies.
# ============================================================

robust_result = optimize_color_range(
    values=values,
    variable_name=VARIABLE,
    focus=FOCUS,
    anomaly_result=None,
)


robust_cpt = (
    OUTPUT_DIR
    / "B_robust_focus_aware.cpt"
)


build_nonuniform_cpt(
    breakpoints=
        robust_result[
            "breakpoints"
        ],

    color_positions=
        robust_result[
            "color_positions"
        ],

    output_path=
        robust_cpt,

    palette=PALETTE,
)


# ============================================================
# C.
# Spatial anomaly analysis
# ============================================================

anomaly_result = (
    analyze_anomaly_regions(
        data=grid,
        modified_z_threshold=3.5,
        min_cells=1,
    )
)


anomaly_aware_result = (
    optimize_color_range(
        values=values,

        variable_name=
            VARIABLE,

        focus=
            FOCUS,

        anomaly_result=
            anomaly_result,

        min_anomaly_region_cells=4,
    )
)


anomaly_aware_cpt = (
    OUTPUT_DIR
    / "C_spatial_anomaly_aware.cpt"
)


build_nonuniform_cpt(
    breakpoints=
        anomaly_aware_result[
            "breakpoints"
        ],

    color_positions=
        anomaly_aware_result[
            "color_positions"
        ],

    output_path=
        anomaly_aware_cpt,

    palette=PALETTE,
)


# ============================================================
# Generate figures
# ============================================================

plot_grid(
    grid=grid,

    cpt_path=
        linear_cpt,

    output_path=
        OUTPUT_DIR
        / "A_linear_full_range.png",

    title=(
        "A. Linear Full Range | "
        f"{VARIABLE} {actual_depth:g} km"
    ),

    lon_name=
        lon_name,

    lat_name=
        lat_name,
)


plot_grid(
    grid=grid,

    cpt_path=
        robust_cpt,

    output_path=
        OUTPUT_DIR
        / "B_robust_focus_aware.png",

    title=(
        "B. Robust Focus-aware | "
        f"{VARIABLE} {actual_depth:g} km"
    ),

    lon_name=
        lon_name,

    lat_name=
        lat_name,
)


plot_grid(
    grid=grid,

    cpt_path=
        anomaly_aware_cpt,

    output_path=
        OUTPUT_DIR
        / "C_spatial_anomaly_aware.png",

    title=(
        "C. Spatial Anomaly-aware | "
        f"{VARIABLE} {actual_depth:g} km"
    ),

    lon_name=
        lon_name,

    lat_name=
        lat_name,
)


# ============================================================
# Console summary
# ============================================================

print()

print("=" * 70)

print(
    "TectonVerse Three-strategy "
    "Color Mapping Comparison"
)

print("=" * 70)


print()
print("Data source:")
print(DATA_PATH)


print()
print("Variable:")
print(VARIABLE)


print()
print("Depth:")
print(
    actual_depth,
    "km",
)


print()
print("Original data range:")
print(
    data_min,
    "to",
    data_max,
)


print()
print("-" * 70)


print()
print("A. LINEAR FULL RANGE")

print(
    "Range:",
    data_min,
    "to",
    data_max,
)


print()
print("-" * 70)


print()
print("B. ROBUST FOCUS-AWARE")

print(
    "Strategy:",
    robust_result[
        "strategy"
    ],
)

print(
    "Display range:",
    robust_result[
        "display_min"
    ],
    "to",
    robust_result[
        "display_max"
    ],
)

print(
    "Clipped below:",
    robust_result[
        "clipped_low_count"
    ],
)

print(
    "Clipped above:",
    robust_result[
        "clipped_high_count"
    ],
)


print()
print("-" * 70)


print()
print(
    "C. SPATIAL ANOMALY-AWARE"
)

print(
    "Strategy:",
    anomaly_aware_result[
        "strategy"
    ],
)

print(
    "Display range:",
    anomaly_aware_result[
        "display_min"
    ],
    "to",
    anomaly_aware_result[
        "display_max"
    ],
)

print(
    "High regions:",
    anomaly_result[
        "high_region_count"
    ],
)

print(
    "Low regions:",
    anomaly_result[
        "low_region_count"
    ],
)

print(
    "Clipped below:",
    anomaly_aware_result[
        "clipped_low_count"
    ],
)

print(
    "Clipped above:",
    anomaly_aware_result[
        "clipped_high_count"
    ],
)


print()
print("-" * 70)


print()
print("Generated figures:")

print(
    OUTPUT_DIR
    / "A_linear_full_range.png"
)

print(
    OUTPUT_DIR
    / "B_robust_focus_aware.png"
)

print(
    OUTPUT_DIR
    / "C_spatial_anomaly_aware.png"
)


print()
print("=" * 70)
print("Comparison completed.")
print("=" * 70)