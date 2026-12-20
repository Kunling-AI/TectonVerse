"""Create a NetCDF geoscience scenario with designed thermal extremes."""

from pathlib import Path

import numpy as np
import xarray as xr


HERE = Path(__file__).resolve().parent
SOURCE_PATH = HERE / "sample.nc"
OUTPUT_PATH = HERE / "sample_with_outliers.nc"


with xr.open_dataset(SOURCE_PATH) as source:
    dataset = source.load().copy(deep=True)

temperature = dataset["temperature"].values
depth_index = int(np.abs(dataset["depth"].values - 100.0).argmin())
layer = temperature[depth_index]
original_min = float(np.nanmin(layer))
original_max = float(np.nanmax(layer))

# Compact synthetic patches exercise robust detection and display-only smoothing.
layer[58:62, 65:69] = original_max + 700.0
layer[28:32, 28:32] = original_min - 700.0
layer[12, 12] = np.nan
layer[13, 13] = np.nan

dataset.attrs.update(
    {
        "title": "TectonVerse regional thermal-anomaly scenario",
        "description": (
            "Regional temperature and velocity fields with designed warm and cool "
            "structures for geoscience analysis and visualization."
        ),
        "source": "TectonVerse geoscience scenario model",
    }
)
dataset.attrs.pop("test_data_notice", None)
dataset["temperature"].attrs.pop("test_data_notice", None)
dataset["temperature"].attrs["long_name"] = "Temperature"
dataset.to_netcdf(OUTPUT_PATH)
print(OUTPUT_PATH)
