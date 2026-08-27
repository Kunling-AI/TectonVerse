import numpy as np
import xarray as xr


longitude = np.linspace(100, 130, 30)

latitude = np.linspace(20, 50, 20)

depth = np.array([
    0,
    50,
    100,
    150,
    200
])


shape = (
    len(depth),
    len(latitude),
    len(longitude)
)


temperature = (
    1300
    + 300 * np.random.random(shape)
)


velocity = (
    6.0
    + 2.0 * np.random.random(shape)
)


dataset = xr.Dataset(

    data_vars={

        "temperature": (
            (
                "depth",
                "latitude",
                "longitude"
            ),
            temperature,
            {
                "units": "K"
            }
        ),

        "velocity": (
            (
                "depth",
                "latitude",
                "longitude"
            ),
            velocity,
            {
                "units": "km/s"
            }
        )
    },

    coords={

        "longitude": longitude,

        "latitude": latitude,

        "depth": (
            "depth",
            depth,
            {
                "units": "km"
            }
        )
    }
)


dataset.to_netcdf(
    "sample_data/sample.nc"
)


print(
    "sample.nc created successfully"
)
