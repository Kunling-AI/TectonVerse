from pathlib import Path

import pygmt

import tectonverse as tecton

from tectonverse.analysis.profiler import profile_data
from tectonverse.analysis.style_advisor import recommend_palette


# ============================================================
# Project paths
# ============================================================

PROJECT_ROOT = Path(__file__).resolve().parents[1]

DATA_PATH = (
    PROJECT_ROOT
    / "sample_data"
    / "sample.nc"
)

OUTPUT_DIR = (
    PROJECT_ROOT
    / "outputs"
)

OUTPUT_DIR.mkdir(
    parents=True,
    exist_ok=True,
)

CPT_PATH = (
    OUTPUT_DIR
    / "temperature_auto.cpt"
)

OUTPUT_PATH = (
    OUTPUT_DIR
    / "temperature_map.png"
)


# ============================================================
# 1. Read NetCDF
# ============================================================

data = tecton.read(
    str(DATA_PATH)
)

ds = data.data


# ============================================================
# 2. Select temperature at 100 km depth
# ============================================================

temperature_100km = (
    ds["temperature"]
    .sel(
        depth=100,
        method="nearest",
    )
    .transpose(
        "latitude",
        "longitude",
    )
)


# ============================================================
# 3. Automatic data profiling
# ============================================================

profile = profile_data(
    temperature_100km,
    variable_name="temperature",
    unit="K",
)


print("\n=== Data Profile ===")

for key, value in profile.items():
    print(f"{key}: {value}")


# ============================================================
# 4. Automatic scientific style recommendation
# ============================================================

recommendation = recommend_palette(
    profile
)


print("\n=== Style Recommendation ===")

print(
    "Palette type:",
    recommendation["palette_type"],
)

print(
    "Candidates:",
    recommendation["candidates"],
)

print(
    "Reason:",
    recommendation["reason"],
)


# ============================================================
# 5. Automatically select first recommended palette
# ============================================================

recommended_palette = (
    recommendation["candidates"][0]
)


# Temporary mapping:
# custom TectonVerse palette names
# -> GMT scientific colormaps
#
# Later this will be replaced by:
#
# palettes.json
#       ↓
# dynamic CPT builder
#       ↓
# PyGMT

palette_map = {
    "cns_warm": "batlow",
    "cns_cool": "batlow",
    "batlow": "batlow",

    "cns_blue_red": "vik",
    "cns_cool_warm": "vik",
    "vik": "vik",

    "categorical_soft": "categorical",
    "categorical_nature": "categorical",
    "categorical_colorblind": "categorical",
}


pygmt_palette = palette_map.get(
    recommended_palette,
    "batlow",
)


print(
    "\n=== Automatic Palette Selection ==="
)

print(
    "Recommended palette:",
    recommended_palette,
)

print(
    "GMT base palette:",
    pygmt_palette,
)


# ============================================================
# 6. Build dynamic CPT using actual data range
# ============================================================

data_min = profile["min"]
data_max = profile["max"]


# Add a small margin so the extreme values
# do not sit exactly on the CPT boundary.

data_range = data_max - data_min

margin = data_range * 0.01

cpt_min = data_min - margin
cpt_max = data_max + margin


pygmt.makecpt(
    cmap=pygmt_palette,
    series=[
        cpt_min,
        cpt_max,
    ],
    continuous=True,
    output=str(CPT_PATH),
)


print(
    "\n=== Dynamic CPT ==="
)

print(
    f"Data range: "
    f"{data_min:.2f} - "
    f"{data_max:.2f} K"
)

print(
    f"CPT range: "
    f"{cpt_min:.2f} - "
    f"{cpt_max:.2f} K"
)

print(
    "CPT saved to:",
    CPT_PATH,
)


# ============================================================
# 7. Plot using TectonVisual
# ============================================================

tecton.plot_map(
    grid=temperature_100km,
    cmap=str(CPT_PATH),
    output_path=str(OUTPUT_PATH),
    title="Temperature at 100 km Depth",
    colorbar_label="Temperature (K)",
)


# ============================================================
# 8. Output
# ============================================================

print(
    "\n=== Figure Output ==="
)

print(
    "Saved to:",
    OUTPUT_PATH,
)
# ============================================================
# 4. Recommend scientific palette
# ============================================================

recommendation = recommend_palette(profile)


# ============================================================
# 5. Print data profile
# ============================================================

print("\n=== Data Profile ===")

for key, value in profile.items():
    print(f"{key}: {value}")


# ============================================================
# 6. Print scientific style recommendation
# ============================================================

print("\n=== Style Recommendation ===")

print("Palette type:", recommendation["palette_type"])
print("Candidates:", recommendation["candidates"])
print("Reason:", recommendation["reason"])


# ============================================================
# 7. Existing PyGMT plotting workflow
# ============================================================
#
# 这里先继续使用你原来的 CPT 文件。
# 当前这一阶段的重点是：
#
# temperature
#     ↓
# DataProfiler
#     ↓
# PaletteAdvisor
#     ↓
# Scientific recommendation
#     ↓
# PyGMT
#
# 下一步再让 recommendation 自动控制 CPT。
# ============================================================


CPT_PATH = "outputs/temperature.cpt"
OUTPUT_PATH = "outputs/temperature_map.png"


tecton.plot_map(
    grid=temperature_100km,
    cmap=CPT_PATH,
    output_path=OUTPUT_PATH,
    title="Temperature at 100 km Depth",
    colorbar_label="Temperature (K)",
)


print("\n=== Figure Output ===")
print(f"Saved to: {OUTPUT_PATH}")
