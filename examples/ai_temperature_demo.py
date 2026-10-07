from pathlib import Path

import pygmt

import tectonverse as tecton

from tectonverse.ai.planner import plan_task
from tectonverse.analysis.profiler import profile_data
from tectonverse.analysis.style_advisor import recommend_palette


# ============================================================
# 1. Project paths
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


# ============================================================
# 2. Natural-language user request
# ============================================================

user_request = (
    "画100 km深度的温度分布，"
    "突出高温异常，风格偏Nature。"
)

print("\n=== User Request ===")
print(user_request)


# ============================================================
# 3. AI planning
# ============================================================

task_spec = plan_task(user_request)

print("\n=== AI TaskSpec ===")

for key, value in task_spec.items():
    print(f"{key}: {value}")


# ============================================================
# 4. Read geological data
# ============================================================

data = tecton.read(
    str(DATA_PATH)
)

ds = data.data


# ============================================================
# 5. Execute AI-selected variable and depth
# ============================================================

variable = task_spec["variable"]
depth = task_spec["depth_km"]

if variable not in ds.data_vars:
    raise ValueError(
        f"Variable '{variable}' not found in dataset. "
        f"Available variables: {list(ds.data_vars)}"
    )

field = (
    ds[variable]
    .sel(
        depth=depth,
        method="nearest",
    )
    .transpose(
        "latitude",
        "longitude",
    )
)

actual_depth = float(
    ds[variable]
    .sel(
        depth=depth,
        method="nearest",
    )
    .coords["depth"]
    .values
)

print("\n=== Data Selection ===")
print("Variable selected by AI:", variable)
print("Requested depth:", depth, "km")
print("Actual depth used:", actual_depth, "km")


# ============================================================
# 6. Deterministic data profiling
# ============================================================

unit = field.attrs.get(
    "units",
    None,
)

profile = profile_data(
    field,
    variable_name=variable,
    unit=unit,
)

print("\n=== Data Profile ===")

for key, value in profile.items():
    print(f"{key}: {value}")


# ============================================================
# 7. Scientific palette recommendation
# ============================================================

recommendation = recommend_palette(
    profile
)

print("\n=== Scientific Style Recommendation ===")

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
# 8. Select renderer palette
# ============================================================

recommended_palette = (
    recommendation["candidates"][0]
)

palette_map = {
    "cns_warm": "batlow",
    "cns_cool": "batlow",
    "batlow": "batlow",

    "cns_blue_red": "vik",
    "cns_cool_warm": "vik",
    "vik": "vik",
}

pygmt_palette = palette_map.get(
    recommended_palette,
    "batlow",
)

print("\n=== Palette Selection ===")
print("Recommended palette:", recommended_palette)
print("GMT base palette:", pygmt_palette)


# ============================================================
# 9. Dynamic CPT
# ============================================================

data_min = profile["min"]
data_max = profile["max"]

data_range = data_max - data_min
margin = data_range * 0.01

CPT_PATH = (
    OUTPUT_DIR
    / "ai_temperature.cpt"
)

OUTPUT_PATH = (
    OUTPUT_DIR
    / "ai_temperature_map.png"
)

pygmt.makecpt(
    cmap=pygmt_palette,
    series=[
        data_min - margin,
        data_max + margin,
    ],
    output=str(CPT_PATH),
)

print("\n=== Dynamic CPT ===")
print(
    f"Range: {data_min:.2f} - "
    f"{data_max:.2f} {unit}"
)


# ============================================================
# 10. Generate title from AI-selected task
# ============================================================

title = (
    f"{variable.capitalize()} "
    f"at {actual_depth:g} km Depth"
)

colorbar_label = (
    f"{variable.capitalize()} ({unit})"
    if unit
    else variable.capitalize()
)


# ============================================================
# 11. Plot
# ============================================================

tecton.plot_map(
    grid=field,
    cmap=str(CPT_PATH),
    output_path=str(OUTPUT_PATH),
    title=title,
    colorbar_label=colorbar_label,
)


# ============================================================
# 12. Final summary
# ============================================================

print("\n=== AI Visualization Workflow ===")

print("Natural language")
print("↓")
print("LLM TaskSpec")
print("↓")
print(f"{variable} @ {actual_depth:g} km")
print("↓")
print("DataProfiler")
print("↓")
print(
    recommendation["palette_type"]
)
print("↓")
print("Dynamic CPT")
print("↓")
print("TectonVisual / PyGMT")

print("\n=== Figure Output ===")
print(OUTPUT_PATH)
