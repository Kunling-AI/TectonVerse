from pathlib import Path

from tectonverse.data.readers.netcdf import (
    read_netcdf
)


def read(file_path: str):
    """
    Automatically select a reader
    according to the file extension.
    """

    path = Path(file_path)

    extension = path.suffix.lower()

    if extension in [
        ".nc",
        ".netcdf"
    ]:

        return read_netcdf(
            file_path
        )

    raise ValueError(
        f"Unsupported file format: {extension}"
    )
