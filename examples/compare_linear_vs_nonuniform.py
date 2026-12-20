from pathlib import Path

import pygmt
import xarray as xr

from tectonverse.visual.range_optimizer import optimize_color_range
from tectonverse.visual.nonuniform_cpt import build_nonuniform_cpt
from tectonverse.visual.map import plot_map


# ============================================================
# Basic settings
# ============================================================

DATA_PATH = "sample_data/sample.nc"

VARIABLE = "temperature"

DEPTH = 100

FOCUS = "high_temperature_anomaly"


# ============================================================
# 1. Read data
# ============================================================

dataset = xr.open_dataset(DATA_PATH)

print()
print("Dataset variables:")
print(list(dataset.data_vars))

print()
print("Dataset coordinates:")
print(list(dataset.coords))


# ============================================================
# 2. Select variable and depth
# ============================================================

if VARIABLE not in dataset.data_vars:
    raise ValueError(
        f"Variable '{VARIABLE}' not found. "
        f"Available variables: {list(dataset.data_vars)}"
    )


variable_data = dataset[VARIABLE]


# Detect depth coordinate
if "depth" in variable_data.coords:
    depth_name = "depth"

elif "depth_km" in variable_data.coords:
    depth_name = "depth_km"

elif "z" in variable_data.coords:
    depth_name = "z"

else:
    raise ValueError(
        "Depth coordinate not found. "
        f"Available coordinates: {list(variable_data.coords)}"
    )


grid = variable_data.sel(
    {
        depth_name: DEPTH
    },
    method="nearest",
)


actual_depth = float(
    grid[depth_name].values
)


print()
print("Requested depth:")
print(DEPTH, "km")

print()

print("Actual depth used:")
print(actual_depth, "km")


# ============================================================
# 3. Detect longitude and latitude coordinates
# ============================================================

longitude_candidates = [
    "lon",
    "longitude",
    "x",
]

latitude_candidates = [
    "lat",
    "latitude",
    "y",
]


lon_name = None

for candidate in longitude_candidates:
    if candidate in grid.coords:
        lon_name = candidate
        break


lat_name = None

for candidate in latitude_candidates:
    if candidate in grid.coords:
        lat_name = candidate
        break


if lon_name is None:
    raise ValueError(
        "Longitude coordinate not found. "
        f"Available coordinates: {list(grid.coords)}"
    )


if lat_name is None:
    raise ValueError(
        "Latitude coordinate not found. "
        f"Available coordinates: {list(grid.coords)}"
    )


print()
print("Coordinate names:")
print("Longitude:", lon_name)
print("Latitude:", lat_name)


# ============================================================
# 4. Define map region
# ============================================================

region = [
    float(grid[lon_name].min()),
    float(grid[lon_name].max()),
    float(grid[lat_name].min()),
    float(grid[lat_name].max()),
]


print()
print("Map region:")
print(region)


# ============================================================
# 5. Original data range
# ============================================================

data_min = float(
    grid.min(skipna=True)
)

data_max = float(
    grid.max(skipna=True)
)


print()
print("Original data range:")
print(
    data_min,
    "to",
    data_max,
)


# ============================================================
# 6. Create output directory
# ============================================================

output_dir = Path(
    "outputs/range_comparison"
)

output_dir.mkdir(
    parents=True,
    exist_ok=True,
)


# ============================================================
# 7. Create normal linear Batlow CPT
# ============================================================

linear_cpt = (
    output_dir
    / "batlow_linear.cpt"
)


pygmt.makecpt(
    cmap="batlow",
    series=[
        data_min,
        data_max,
    ],
    continuous=True,
    output=str(linear_cpt),
)


print()
print("Linear CPT:")
print(linear_cpt)


# ============================================================
# 8. Run Color Range Optimizer
# ============================================================

range_result = optimize_color_range(
    values=grid.values,
    variable_name=VARIABLE,
    focus=FOCUS,
)


print()
print("Color range optimization finished.")

print()
print("Strategy:")
print(
    range_result["strategy"]
)

print()
print("Recommended display range:")
print(
    range_result["display_min"],
    "to",
    range_result["display_max"],
)

print()
print("Focus interval:")
print(
    range_result["focus_interval"]
)


# ============================================================
# 9. Build anomaly-aware non-uniform CPT
# ============================================================

nonuniform_cpt = (
    output_dir
    / "batlow_high_focus.cpt"
)


build_nonuniform_cpt(
    breakpoints=range_result["breakpoints"],
    color_positions=range_result["color_positions"],
    output_path=nonuniform_cpt,
    palette="batlow",
)


print()
print("Non-uniform CPT:")
print(nonuniform_cpt)


# ============================================================
# 10. Plot A - Linear Batlow
# ============================================================

linear_output = (
    output_dir
    / "A_linear_batlow.png"
)


print()
print("Generating figure A...")


plot_map(
    grid=grid,
    cmap=str(linear_cpt),
    output_path=str(linear_output),
    title=(
        f"A. Linear Batlow | "
        f"{VARIABLE} @ {actual_depth:g} km"
    ),
    colorbar_label="Temperature (K)",
    region=region,
    style="nature_like",
)


print(
    "Figure A generated:",
    linear_output,
)


# ============================================================
# 11. Plot B - Anomaly-aware Batlow
# ============================================================

nonuniform_output = (
    output_dir
    / "B_anomaly_aware_batlow.png"
)


print()
print("Generating figure B...")


plot_map(
    grid=grid,
    cmap=str(nonuniform_cpt),
    output_path=str(nonuniform_output),
    title=(
        f"B. Anomaly-aware Batlow | "
        f"{VARIABLE} @ {actual_depth:g} km"
    ),
    colorbar_label="Temperature (K)",
    region=region,
    style="nature_like",
)


print(
    "Figure B generated:",
    nonuniform_output,
)


# ============================================================
# 12. Final summary
# ============================================================

print()
print("=" * 70)

print(
    "TectonVerse Color Mapping Comparison"
)

print("=" * 70)


print()
print("Variable:")
print(VARIABLE)


print()
print("Depth:")
print(actual_depth, "km")


print()
print("Scientific focus:")
print(FOCUS)


print()
print("Strategy:")
print(
    range_result["strategy"]
)


print()
print("Original data range:")
print(
    range_result["data_min"],
    "to",
    range_result["data_max"],
)


print()
print("Recommended display range:")
print(
    range_result["display_min"],
    "to",
    range_result["display_max"],
)


print()
print("Focus interval:")
print(
    range_result["focus_interval"]
)


print()
print("Scientific critical value:")
print(
    range_result["critical_value"]
)


print()
print("Breakpoints:")

for value in range_result["breakpoints"]:
    print(
        f"{value:.3f}"
    )


print()
print("Color positions:")

for value in range_result["color_positions"]:
    print(value)


print()
print("Generated files:")

print(
    "Linear CPT:",
    linear_cpt,
)

print(
    "Non-uniform CPT:",
    nonuniform_cpt,
)

print(
    "Figure A:",
    linear_output,
)

print(
    "Figure B:",
    nonuniform_output,
)


print()
print("=" * 70)
print("Comparison completed successfully.")
print("=" * 70)