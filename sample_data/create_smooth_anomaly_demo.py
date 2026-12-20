from pathlib import Path

import numpy as np
import xarray as xr


# ============================================================
# Paths
# ============================================================

INPUT_PATH = Path(
    "sample_data/sample.nc"
)

OUTPUT_PATH = (
    Path.home()
    / "Desktop"
    / "TectonVerse_demo_smooth.nc"
)


# ============================================================
# Settings
# ============================================================

VARIABLE = "temperature"

TARGET_DEPTH = 100.0


# ============================================================
# Read original clean synthetic dataset
# ============================================================

dataset = xr.open_dataset(
    INPUT_PATH
).load()


if VARIABLE not in dataset.data_vars:

    raise ValueError(
        f"Variable '{VARIABLE}' not found."
    )


temperature = dataset[
    VARIABLE
].copy()


# ============================================================
# Detect coordinates
# ============================================================

if "lon" in temperature.coords:

    lon_name = "lon"

elif "longitude" in temperature.coords:

    lon_name = "longitude"

else:

    raise ValueError(
        "Longitude coordinate not found."
    )


if "lat" in temperature.coords:

    lat_name = "lat"

elif "latitude" in temperature.coords:

    lat_name = "latitude"

else:

    raise ValueError(
        "Latitude coordinate not found."
    )


if "depth" in temperature.coords:

    depth_name = "depth"

elif "depth_km" in temperature.coords:

    depth_name = "depth_km"

elif "z" in temperature.coords:

    depth_name = "z"

else:

    raise ValueError(
        "Depth coordinate not found."
    )


# ============================================================
# Select nearest depth
# ============================================================

depth_values = np.asarray(
    temperature[
        depth_name
    ].values,
    dtype=float,
)


depth_index = int(
    np.argmin(
        np.abs(
            depth_values
            - TARGET_DEPTH
        )
    )
)


actual_depth = float(
    depth_values[
        depth_index
    ]
)


base_slice = temperature.isel(
    {
        depth_name:
            depth_index
    }
)


# ============================================================
# Build latitude / longitude grids
# ============================================================

longitude = base_slice[
    lon_name
]

latitude = base_slice[
    lat_name
]


lon_grid, lat_grid = xr.broadcast(
    longitude,
    latitude,
)


# ============================================================
# Smooth HIGH anomaly
#
# Center:
# ~116.5 E, 34.5 N
#
# Gaussian spatial structure:
# strongest in the center,
# gradually weaker toward the outside.
# ============================================================

HIGH_CENTER_LON = 116.5
HIGH_CENTER_LAT = 34.5

HIGH_SIGMA_LON = 1.25
HIGH_SIGMA_LAT = 1.05

HIGH_AMPLITUDE = 300.0


high_anomaly = (
    HIGH_AMPLITUDE
    * np.exp(
        -0.5
        * (
            (
                (
                    lon_grid
                    - HIGH_CENTER_LON
                )
                / HIGH_SIGMA_LON
            )
            ** 2
            +
            (
                (
                    lat_grid
                    - HIGH_CENTER_LAT
                )
                / HIGH_SIGMA_LAT
            )
            ** 2
        )
    )
)


# ============================================================
# Smooth LOW anomaly
#
# Center:
# ~107.5 E, 27.5 N
# ============================================================

LOW_CENTER_LON = 107.5
LOW_CENTER_LAT = 27.5

LOW_SIGMA_LON = 1.15
LOW_SIGMA_LAT = 0.95

LOW_AMPLITUDE = -260.0


low_anomaly = (
    LOW_AMPLITUDE
    * np.exp(
        -0.5
        * (
            (
                (
                    lon_grid
                    - LOW_CENTER_LON
                )
                / LOW_SIGMA_LON
            )
            ** 2
            +
            (
                (
                    lat_grid
                    - LOW_CENTER_LAT
                )
                / LOW_SIGMA_LAT
            )
            ** 2
        )
    )
)


# ============================================================
# Align anomaly fields with the original 2D grid
# ============================================================

high_anomaly = high_anomaly.transpose(
    *base_slice.dims
)

low_anomaly = low_anomaly.transpose(
    *base_slice.dims
)


# ============================================================
# Add smooth anomalies
# ============================================================

modified_slice = (
    base_slice
    + high_anomaly
    + low_anomaly
)


temperature.loc[
    {
        depth_name:
            actual_depth
    }
] = modified_slice


dataset[
    VARIABLE
] = temperature


# ============================================================
# Save
# ============================================================

dataset.to_netcdf(
    OUTPUT_PATH
)


# ============================================================
# Summary
# ============================================================

original_values = np.asarray(
    base_slice.values,
    dtype=float,
)

modified_values = np.asarray(
    modified_slice.values,
    dtype=float,
)


print()

print("=" * 70)

print(
    "TectonVerse Smooth "
    "Anomaly Demo Created"
)

print("=" * 70)


print()
print("Output:")
print(
    OUTPUT_PATH
)


print()
print("Depth:")
print(
    actual_depth,
    "km"
)


print()
print("Original range:")

print(
    float(
        np.nanmin(
            original_values
        )
    ),
    "to",
    float(
        np.nanmax(
            original_values
        )
    ),
)


print()
print("Modified range:")

print(
    float(
        np.nanmin(
            modified_values
        )
    ),
    "to",
    float(
        np.nanmax(
            modified_values
        )
    ),
)


print()
print("High anomaly:")

print(
    "Center:",
    HIGH_CENTER_LON,
    "E,",
    HIGH_CENTER_LAT,
    "N"
)

print(
    "Maximum added amplitude:",
    HIGH_AMPLITUDE,
    "K"
)


print()
print("Low anomaly:")

print(
    "Center:",
    LOW_CENTER_LON,
    "E,",
    LOW_CENTER_LAT,
    "N"
)

print(
    "Maximum added amplitude:",
    LOW_AMPLITUDE,
    "K"
)


print()
print("=" * 70)