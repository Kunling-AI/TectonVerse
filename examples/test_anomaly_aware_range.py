from pathlib import Path

import xarray as xr

from tectonverse.analysis.anomaly_regions import (
    analyze_anomaly_regions,
)

from tectonverse.visual.range_optimizer import (
    optimize_color_range,
)


# ============================================================
# Settings
# ============================================================

DATA_PATH = Path(__file__).resolve().parents[1] / "sample_data/benchmark_absolute_temperature.nc"

VARIABLE = "temperature"

DEPTH = 100

FOCUS = "high_temperature_anomaly"


# ============================================================
# Load data
# ============================================================

dataset = xr.open_dataset(
    DATA_PATH
)


variable_data = dataset[
    VARIABLE
]


# ============================================================
# Detect depth coordinate
# ============================================================

if "depth" in variable_data.coords:

    depth_name = "depth"

elif "depth_km" in variable_data.coords:

    depth_name = "depth_km"

elif "z" in variable_data.coords:

    depth_name = "z"

else:

    raise ValueError(
        "Depth coordinate not found."
    )


# ============================================================
# Select requested depth
# ============================================================

grid = variable_data.sel(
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


# ============================================================
# Step 1: anomaly region analysis
# ============================================================

anomaly_result = (
    analyze_anomaly_regions(
        data=grid,
        modified_z_threshold=3.5,
        min_cells=1,
    )
)


# ============================================================
# Step 2: anomaly-aware range optimization
# ============================================================

range_result = (
    optimize_color_range(
        values=grid.values,
        variable_name=VARIABLE,
        focus=FOCUS,
        anomaly_result=
            anomaly_result,
        min_anomaly_region_cells=4,
    )
)


# ============================================================
# Output
# ============================================================

print()

print("=" * 70)

print(
    "TectonVerse Anomaly-aware "
    "Color Range Test"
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
print("-" * 70)


print()
print("Detected high anomaly regions:")
print(
    anomaly_result[
        "high_region_count"
    ]
)


print()
print("Detected low anomaly regions:")
print(
    anomaly_result[
        "low_region_count"
    ]
)


print()
print("High anomaly points:")
print(
    anomaly_result[
        "high_point_count"
    ]
)


print()
print("Low anomaly points:")
print(
    anomaly_result[
        "low_point_count"
    ]
)


print()
print("-" * 70)


print()
print("Color mapping strategy:")
print(
    range_result[
        "strategy"
    ]
)


print()
print("Original data range:")
print(
    range_result[
        "data_min"
    ],
    "to",
    range_result[
        "data_max"
    ],
)


print()
print("Robust background range:")
print(
    range_result[
        "robust_min"
    ],
    "to",
    range_result[
        "robust_max"
    ],
)


print()
print("Final display range:")
print(
    range_result[
        "display_min"
    ],
    "to",
    range_result[
        "display_max"
    ],
)


print()
print("Focus interval:")
print(
    range_result[
        "focus_interval"
    ]
)


print()
print("Anomaly interval:")
print(
    range_result[
        "anomaly_interval"
    ]
)


print()
print("-" * 70)


print()
print("Anomaly influence:")

anomaly_influence = (
    range_result[
        "anomaly_influence"
    ]
)

for key, value in (
    anomaly_influence.items()
):

    print(
        key,
        ":",
        value,
    )


print()
print("-" * 70)


print()
print("Breakpoints:")

for value in (
    range_result[
        "breakpoints"
    ]
):

    print(
        f"{value:.3f}"
    )


print()
print("Color positions:")

for value in (
    range_result[
        "color_positions"
    ]
):

    print(value)


print()
print("-" * 70)


print()
print(
    "Values below display range:"
)

print(
    range_result[
        "clipped_low_count"
    ]
)


print()
print(
    "Values above display range:"
)

print(
    range_result[
        "clipped_high_count"
    ]
)


print()
print("=" * 70)

print(
    "Anomaly-aware range "
    "optimization completed."
)

print("=" * 70)