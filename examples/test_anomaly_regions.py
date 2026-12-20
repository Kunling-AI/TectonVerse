from pathlib import Path

import xarray as xr

from tectonverse.analysis.anomaly_regions import (
    analyze_anomaly_regions,
)


# ============================================================
# Settings
# ============================================================

VARIABLE = "temperature"

DEPTH = 100


# ============================================================
# Find test data automatically
# ============================================================

candidate_paths = [
    Path(__file__).resolve().parents[1] / "sample_data/benchmark_absolute_temperature.nc",
    Path("TectonVerse_demo.nc"),
    Path("sample_data/TectonVerse_demo.nc"),
    Path("sample_data/sample.nc"),
]


DATA_PATH = None


for candidate in candidate_paths:

    if candidate.exists():

        DATA_PATH = candidate

        break


if DATA_PATH is None:

    raise FileNotFoundError(
        "No test NetCDF file found."
    )


print()
print("=" * 70)
print("TectonVerse Anomaly Region Analyzer")
print("=" * 70)

print()
print("Data source:")
print(DATA_PATH)


# ============================================================
# Read dataset
# ============================================================

dataset = xr.open_dataset(
    DATA_PATH
)


if VARIABLE not in dataset.data_vars:

    raise ValueError(
        f"Variable '{VARIABLE}' not found. "
        f"Available variables: "
        f"{list(dataset.data_vars)}"
    )


variable_data = dataset[
    VARIABLE
]


# ============================================================
# Detect depth coordinate
# ============================================================

depth_candidates = [
    "depth",
    "depth_km",
    "z",
]


depth_name = None


for candidate in depth_candidates:

    if candidate in variable_data.coords:

        depth_name = candidate

        break


if depth_name is None:

    raise ValueError(
        "Depth coordinate not found. "
        f"Available coordinates: "
        f"{list(variable_data.coords)}"
    )


# ============================================================
# Select depth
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


print()
print("Variable:")
print(VARIABLE)

print()
print("Requested depth:")
print(DEPTH, "km")

print()
print("Actual depth:")
print(actual_depth, "km")


# ============================================================
# Analyze anomaly regions
# ============================================================

result = analyze_anomaly_regions(
    data=grid,
    modified_z_threshold=3.5,
    min_cells=1,
)


# ============================================================
# General results
# ============================================================

print()
print("-" * 70)

print("Detection method:")
print(
    result["method"]
)

print()
print("Valid values:")
print(
    result["valid_count"]
)

print()
print("High anomaly points:")
print(
    result["high_point_count"]
)

print()
print("Low anomaly points:")
print(
    result["low_point_count"]
)

print()
print("Total anomaly points:")
print(
    result["anomaly_point_count"]
)

print()
print("Anomaly ratio:")
print(
    f"{result['anomaly_ratio'] * 100:.4f}%"
)

print()
print("High anomaly regions:")
print(
    result["high_region_count"]
)

print()
print("Low anomaly regions:")
print(
    result["low_region_count"]
)


# ============================================================
# High anomaly regions
# ============================================================

print()
print("=" * 70)
print("HIGH ANOMALY REGIONS")
print("=" * 70)


if not result["high_regions"]:

    print()
    print(
        "No high anomaly regions detected."
    )


for region in result["high_regions"]:

    print()
    print(
        region["region_id"]
    )

    print(
        "Grid cells:",
        region["n_cells"],
    )

    print(
        "Center:",
        f"{region['center_longitude']:.3f}°E, "
        f"{region['center_latitude']:.3f}°N",
    )

    print(
        "Longitude range:",
        f"{region['longitude_min']:.3f}"
        " to "
        f"{region['longitude_max']:.3f}",
    )

    print(
        "Latitude range:",
        f"{region['latitude_min']:.3f}"
        " to "
        f"{region['latitude_max']:.3f}",
    )

    print(
        "Peak value:",
        f"{region['peak_value']:.3f}",
    )

    print(
        "Peak location:",
        f"{region['peak_longitude']:.3f}°E, "
        f"{region['peak_latitude']:.3f}°N",
    )

    print(
        "Mean value:",
        f"{region['value_mean']:.3f}",
    )

    print(
        "Spatial pattern:",
        region["spatial_pattern"],
    )


# ============================================================
# Low anomaly regions
# ============================================================

print()
print("=" * 70)
print("LOW ANOMALY REGIONS")
print("=" * 70)


if not result["low_regions"]:

    print()
    print(
        "No low anomaly regions detected."
    )


for region in result["low_regions"]:

    print()
    print(
        region["region_id"]
    )

    print(
        "Grid cells:",
        region["n_cells"],
    )

    print(
        "Center:",
        f"{region['center_longitude']:.3f}°E, "
        f"{region['center_latitude']:.3f}°N",
    )

    print(
        "Longitude range:",
        f"{region['longitude_min']:.3f}"
        " to "
        f"{region['longitude_max']:.3f}",
    )

    print(
        "Latitude range:",
        f"{region['latitude_min']:.3f}"
        " to "
        f"{region['latitude_max']:.3f}",
    )

    print(
        "Peak value:",
        f"{region['peak_value']:.3f}",
    )

    print(
        "Peak location:",
        f"{region['peak_longitude']:.3f}°E, "
        f"{region['peak_latitude']:.3f}°N",
    )

    print(
        "Mean value:",
        f"{region['value_mean']:.3f}",
    )

    print(
        "Spatial pattern:",
        region["spatial_pattern"],
    )


print()
print("=" * 70)
print("Anomaly region analysis completed.")
print("=" * 70)