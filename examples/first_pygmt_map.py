import tectonverse as tecton

from tectonverse.analysis.profiler import profile_data
from tectonverse.analysis.style_advisor import recommend_palette


# ============================================================
# 1. Read synthetic NetCDF data
# ============================================================

data = tecton.read("sample_data/sample.nc")

ds = data.data


# ============================================================
# 2. Select temperature at 100 km depth
# ============================================================

temperature_100km = (
    ds["temperature"]
    .sel(depth=100, method="nearest")
    .transpose("latitude", "longitude")
)


# ============================================================
# 3. Analyze data automatically
# ============================================================

profile = profile_data(
    temperature_100km,
    variable_name="temperature",
    unit="K",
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
