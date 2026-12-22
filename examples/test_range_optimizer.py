import xarray as xr

from tectonverse.visual.range_optimizer import optimize_color_range


DATA_PATH = "sample_data/sample.nc"
VARIABLE = "temperature"
DEPTH = 100


dataset = xr.open_dataset(DATA_PATH)

data = dataset[VARIABLE].sel(
    depth=DEPTH,
    method="nearest",
)

result = optimize_color_range(
    values=data.values,
    variable_name=VARIABLE,
    focus="high_temperature_anomaly",
)


print()
print("=" * 60)
print("TectonVerse Color Range Optimizer")
print("=" * 60)

print("\nVariable:")
print(result["variable"])

print("\nScientific focus:")
print(result["focus"])

print("\nStrategy:")
print(result["strategy"])

print("\nOriginal data range:")
print(result["data_min"], "to", result["data_max"])

print("\nRecommended display range:")
print(result["display_min"], "to", result["display_max"])

print("\nFocus interval:")
print(result["focus_interval"])

print("\nScientific critical value:")
print(result["critical_value"])

print("\nBreakpoints:")
for value in result["breakpoints"]:
    print(value)

print("\nColor positions:")
for value in result["color_positions"]:
    print(value)

print("\nValues below display range:")
print(result["clipped_low_count"])

print("\nValues above display range:")
print(result["clipped_high_count"])

print("\nQuantiles:")
for key, value in result["quantiles"].items():
    print(key, "=", value)

print()
print("=" * 60)

print()
print("=" * 60)
print("Additional Tests")
print("=" * 60)


# ------------------------------------------------------------
# Test 1: low-value focus
# ------------------------------------------------------------

low_result = optimize_color_range(
    values=data.values,
    variable_name=VARIABLE,
    focus="low_temperature_anomaly",
)

print()
print("TEST 1 - Low temperature focus")
print("Strategy:", low_result["strategy"])
print("Critical value:", low_result["critical_value"])
print("Focus interval:", low_result["focus_interval"])
print("Color positions:", low_result["color_positions"])


# ------------------------------------------------------------
# Test 2: no explicit focus
# ------------------------------------------------------------

balanced_result = optimize_color_range(
    values=data.values,
    variable_name=VARIABLE,
    focus=None,
)

print()
print("TEST 2 - No explicit focus")
print("Strategy:", balanced_result["strategy"])
print("Critical value:", balanced_result["critical_value"])
print("Focus interval:", balanced_result["focus_interval"])
print("Color positions:", balanced_result["color_positions"])


# ------------------------------------------------------------
# Test 3: topography with meaningful zero
# ------------------------------------------------------------

test_topography = [
    -5000,
    -3000,
    -1000,
    -100,
    0,
    100,
    500,
    1500,
    3000,
]

topography_result = optimize_color_range(
    values=test_topography,
    variable_name="topography",
)

print()
print("TEST 3 - Topography")
print("Strategy:", topography_result["strategy"])
print("Critical value:", topography_result["critical_value"])
print("Display range:")
print(
    topography_result["display_min"],
    "to",
    topography_result["display_max"],
)

print()
print("=" * 60)