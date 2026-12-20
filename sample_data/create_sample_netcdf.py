from pathlib import Path

import numpy as np
import xarray as xr


# ============================================================
# Output path
# ============================================================

OUTPUT_PATH = Path(__file__).resolve().parent / "sample.nc"


# ============================================================
# 1. Coordinates
# ============================================================

longitude = np.linspace(100.0, 130.0, 121)
latitude = np.linspace(20.0, 50.0, 121)

depth = np.array(
    [0.0, 50.0, 100.0, 150.0, 200.0]
)

lon2d, lat2d = np.meshgrid(
    longitude,
    latitude
)


# ============================================================
# 2. Helper function
# ============================================================

def gaussian2d(
    lon,
    lat,
    lon0,
    lat0,
    sigma_lon,
    sigma_lat,
):
    return np.exp(
        -(
            ((lon - lon0) ** 2)
            / (2.0 * sigma_lon ** 2)
            +
            ((lat - lat0) ** 2)
            / (2.0 * sigma_lat ** 2)
        )
    )


# ============================================================
# 3. Generate synthetic temperature field
# ============================================================

temperature_layers = []

for current_depth in depth:

    # Background temperature increases with depth
    background = (
        1100.0
        + current_depth * 3.2
        + 1.4 * (lat2d - 35.0)
        + 0.8 * (lon2d - 115.0)
    )

    # Main warm anomaly
    warm_anomaly_1 = (
        115.0
        * gaussian2d(
            lon2d,
            lat2d,
            lon0=116.0,
            lat0=34.0,
            sigma_lon=4.8,
            sigma_lat=4.0,
        )
    )

    # Secondary warm anomaly
    warm_anomaly_2 = (
        70.0
        * gaussian2d(
            lon2d,
            lat2d,
            lon0=124.0,
            lat0=42.0,
            sigma_lon=3.2,
            sigma_lat=4.5,
        )
    )

    # Cool anomaly
    cool_anomaly = (
        -105.0
        * gaussian2d(
            lon2d,
            lat2d,
            lon0=108.0,
            lat0=43.0,
            sigma_lon=4.0,
            sigma_lat=3.5,
        )
    )

    # Regional long-wavelength variation
    regional_variation = (
        28.0
        * np.sin(
            (lon2d - 100.0)
            / 30.0
            * 2.0
            * np.pi
        )
        * np.cos(
            (lat2d - 20.0)
            / 30.0
            * np.pi
        )
    )

    # Anomalies strongest near 100 km
    depth_factor = np.exp(
        -(
            (current_depth - 100.0) ** 2
        )
        / (
            2.0 * 90.0 ** 2
        )
    )

    temperature = (
        background
        + warm_anomaly_1 * depth_factor
        + warm_anomaly_2 * depth_factor
        + cool_anomaly * depth_factor
        + regional_variation
    )

    temperature_layers.append(
        temperature
    )


temperature_data = np.stack(
    temperature_layers,
    axis=0
)


# ============================================================
# 4. Generate synthetic velocity field
# ============================================================

velocity_layers = []

for current_depth in depth:

    background_velocity = (
        7.4
        + current_depth * 0.0025
    )

    low_velocity_anomaly = (
        -0.45
        * gaussian2d(
            lon2d,
            lat2d,
            lon0=116.0,
            lat0=34.0,
            sigma_lon=4.5,
            sigma_lat=4.0,
        )
    )

    high_velocity_anomaly = (
        0.35
        * gaussian2d(
            lon2d,
            lat2d,
            lon0=108.0,
            lat0=43.0,
            sigma_lon=4.0,
            sigma_lat=3.5,
        )
    )

    depth_factor = np.exp(
        -(
            (current_depth - 100.0) ** 2
        )
        / (
            2.0 * 100.0 ** 2
        )
    )

    velocity = (
        background_velocity
        + low_velocity_anomaly * depth_factor
        + high_velocity_anomaly * depth_factor
    )

    velocity_layers.append(
        velocity
    )


velocity_data = np.stack(
    velocity_layers,
    axis=0
)


# ============================================================
# 5. Create xarray Dataset
# ============================================================

dataset = xr.Dataset(
    data_vars={
        "temperature": (
            (
                "depth",
                "latitude",
                "longitude",
            ),
            temperature_data,
            {
                "long_name": "Temperature",
                "units": "K",
            },
        ),

        "velocity": (
            (
                "depth",
                "latitude",
                "longitude",
            ),
            velocity_data,
            {
                "long_name": "Seismic velocity",
                "units": "km/s",
            },
        ),
    },

    coords={
        "longitude": (
            "longitude",
            longitude,
            {
                "units": "degrees_east",
            },
        ),

        "latitude": (
            "latitude",
            latitude,
            {
                "units": "degrees_north",
            },
        ),

        "depth": (
            "depth",
            depth,
            {
                "units": "km",
                "positive": "down",
            },
        ),
    },

    attrs={
        "title": "TectonVerse regional geoscience scenario",

        "description": (
            "Smooth regional geological fields designed for scientific "
            "analysis and visualization."
        ),

        "source": (
            "TectonVerse geoscience scenario model"
        ),
    },
)


# ============================================================
# 6. Save NetCDF
# ============================================================

dataset.to_netcdf(
    OUTPUT_PATH
)


# ============================================================
# 7. Print summary
# ============================================================

temperature_100km = (
    dataset["temperature"]
    .sel(
        depth=100.0
    )
)


print(
    "Synthetic NetCDF created successfully."
)

print(
    f"Saved to: {OUTPUT_PATH}"
)


print(
    "\nDataset dimensions:"
)

print(
    dataset.sizes
)


print(
    "\nTemperature at 100 km:"
)

print(
    f"min = "
    f"{float(temperature_100km.min()):.2f} K"
)

print(
    f"max = "
    f"{float(temperature_100km.max()):.2f} K"
)

print(
    f"mean = "
    f"{float(temperature_100km.mean()):.2f} K"
)
