import xarray as xr

from tectonverse.visual.range_optimizer import optimize_color_range
from tectonverse.visual.nonuniform_cpt import build_nonuniform_cpt


DATA_PATH = "sample_data/sample.nc"

VARIABLE = "temperature"

DEPTH = 100


dataset = xr.open_dataset(DATA_PATH)

data = dataset[VARIABLE].sel(
    depth=DEPTH,
    method="nearest",
)


range_result = optimize_color_range(
    values=data.values,
    variable_name=VARIABLE,
    focus="high_temperature_anomaly",
)


cpt_path = build_nonuniform_cpt(
    breakpoints=range_result["breakpoints"],
    color_positions=range_result["color_positions"],
    output_path="outputs/batlow_high_focus.cpt",
    palette="batlow",
)


print()
print("=" * 60)

print("Non-uniform CPT generated successfully")

print("=" * 60)

print()

print("CPT path:")
print(cpt_path)

print()

print("Breakpoints:")

for value in range_result["breakpoints"]:
    print(value)

print()

print("Color positions:")

for value in range_result["color_positions"]:
    print(value)

print()

print("=" * 60)