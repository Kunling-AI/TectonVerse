from pathlib import Path

from tectonverse.data.readers.netcdf import (
    read_netcdf
)

from tectonverse.data.readers.csv import (
    read_csv
)

from tectonverse.data.readers.hdf5 import read_hdf5


def read(file_path: str):

    path = Path(file_path)

    extension = path.suffix.lower()


    if extension in [
        ".nc",
        ".netcdf"
    ]:

        return read_netcdf(
            file_path
        )


    elif extension == ".csv":

        return read_csv(
            file_path
        )

    elif extension in [
        ".h5",
        ".hdf5"
    ]:

        return read_hdf5(
            file_path
        )

    raise ValueError(
        f"Unsupported file format: {extension}"
    )
