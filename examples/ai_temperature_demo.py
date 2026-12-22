from pathlib import Path

import numpy as np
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
focus = task_spec.get("focus", "none")
style = task_spec.get("style", "auto")

if variable not in ds.data_vars:
    raise ValueError(
        f"Variable '{variable}' not found in dataset. "
        f"Available variables: {list(ds.data_vars)}"
    )

selected = (
    ds[variable]
    .sel(
        depth=depth,
        method="nearest",
    )
)

field = selected.transpose(
    "latitude",
    "longitude",
)

actual_depth = float(
    selected.coords["depth"].values
)

print("\n=== Data Selection ===")
print("Variable selected by AI:", variable)
print("Requested depth:", depth, "km")
print("Actual depth used:", actual_depth, "km")
print("Focus selected by AI:", focus)
print("Style selected by AI:", style)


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

palette_type = recommendation["palette_type"]

print("\n=== Scientific Style Recommendation ===")
print("Palette type:", palette_type)
print("Candidates:", recommendation["candidates"])
print("Reason:", recommendation["reason"])


# ============================================================
# 8. Style presets
# ============================================================

STYLE_PRESETS = {
    "nature_like": {
        "sequential_palette": "batlow",
        "diverging_palette": "vik",
        "title_template": "{variable_cap}, {depth:g} km",
        "colorbar_template": "{variable_cap} ({unit})",
        "note": (
            "Nature-like preset: restrained scientific palette, "
            "concise title, and clean presentation."
        ),
    },

    "cns_like": {
        "sequential_palette": "batlow",
        "diverging_palette": "vik",
        "title_template": "{variable_cap} at {depth:g} km Depth",
        "colorbar_template": "{variable_cap} ({unit})",
        "note": (
            "CNS-like preset: standard scientific map title and "
            "journal-style presentation."
        ),
    },

    "neutral": {
        "sequential_palette": "batlow",
        "diverging_palette": "vik",
        "title_template": "{variable_cap} at {depth:g} km Depth",
        "colorbar_template": "{variable_cap} ({unit})",
        "note": (
            "Neutral preset: default TectonVerse visualization style."
        ),
    },
}

style_preset = STYLE_PRESETS.get(
    style,
    STYLE_PRESETS["neutral"],
)

print("\n=== Style Preset ===")
print("Style:", style)
print("Preset note:", style_preset["note"])


# ============================================================
# 9. Style-aware palette selection
# ============================================================

if palette_type == "sequential":
    pygmt_palette = style_preset["sequential_palette"]

elif palette_type == "diverging":
    pygmt_palette = style_preset["diverging_palette"]

else:
    pygmt_palette = "batlow"

print("\n=== Palette Selection ===")
print("Style-driven GMT palette:", pygmt_palette)


# ============================================================
# 10. Focus-aware range control
# ============================================================

values = field.values
valid_values = values[np.isfinite(values)]

data_min = float(np.min(valid_values))
data_max = float(np.max(valid_values))

q25 = float(np.percentile(valid_values, 25))
q50 = float(np.percentile(valid_values, 50))
q75 = float(np.percentile(valid_values, 75))
q90 = float(np.percentile(valid_values, 90))

cpt_min = data_min
cpt_max = data_max

focus_note = "No special focus adjustment applied."

if focus == "high_temperature_anomaly":
    cpt_min = q25
    cpt_max = data_max
    focus_note = (
        "High-temperature focus detected. "
        "CPT lower bound shifted to the 25th percentile "
        "to increase contrast in the upper-value range."
    )

elif focus == "low_temperature_anomaly":
    cpt_min = data_min
    cpt_max = q75
    focus_note = (
        "Low-temperature focus detected. "
        "CPT upper bound shifted to the 75th percentile "
        "to increase contrast in the lower-value range."
    )

elif focus == "high_values":
    cpt_min = q25
    cpt_max = data_max
    focus_note = "High-value focus detected."

elif focus == "low_values":
    cpt_min = data_min
    cpt_max = q75
    focus_note = "Low-value focus detected."

print("\n=== Focus-Aware Visualization ===")
print(f"Focus: {focus}")
print(f"Q25: {q25:.2f}")
print(f"Median: {q50:.2f}")
print(f"Q75: {q75:.2f}")
print(f"Q90: {q90:.2f}")
print(f"CPT range: {cpt_min:.2f} - {cpt_max:.2f}")
print("Decision:", focus_note)


# ============================================================
# 11. Build dynamic CPT
# ============================================================

CPT_PATH = (
    OUTPUT_DIR
    / "ai_temperature_focus_style.cpt"
)

OUTPUT_PATH = (
    OUTPUT_DIR
    / "ai_temperature_focus_style_map.png"
)

pygmt.makecpt(
    cmap=pygmt_palette,
    series=[
        cpt_min,
        cpt_max,
    ],
    output=str(CPT_PATH),
)


# ============================================================
# 12. Generate title and colorbar label
# ============================================================

variable_cap = variable.capitalize()

if unit:
    colorbar_label = style_preset["colorbar_template"].format(
        variable_cap=variable_cap,
        unit=unit,
    )
else:
    colorbar_label = variable_cap

title = style_preset["title_template"].format(
    variable_cap=variable_cap,
    depth=actual_depth,
)


# ============================================================
# 13. Plot
# ============================================================

tecton.plot_map(
    grid=field,
    cmap=str(CPT_PATH),
    output_path=str(OUTPUT_PATH),
    title=title,
    colorbar_label=colorbar_label,
    style=style,
)


# ============================================================
# 14. Final workflow summary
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
print(f"Palette type: {palette_type}")
print("↓")
print(f"Focus control: {focus}")
print("↓")
print(f"Style preset: {style}")
print("↓")
print("Dynamic CPT")
print("↓")
print("TectonVisual / PyGMT")

print("\n=== Figure Output ===")
print(OUTPUT_PATH)