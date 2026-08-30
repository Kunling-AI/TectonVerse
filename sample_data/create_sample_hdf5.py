import h5py
import numpy as np


with h5py.File(
    "sample_data/sample.h5",
    "w"
) as file:

    coordinates = file.create_group(
        "coordinates"
    )

    coordinates.create_dataset(
        "longitude",
        data=np.linspace(
            100,
            130,
            30
        )
    )

    coordinates.create_dataset(
        "latitude",
        data=np.linspace(
            20,
            50,
            20
        )
    )

    model = file.create_group(
        "model"
    )

    velocity = model.create_dataset(

        "velocity",

        data=(
            6
            + 2
            * np.random.random(
                (
                    20,
                    30
                )
            )
        )
    )

    velocity.attrs[
        "units"
    ] = "km/s"


print(
    "sample.h5 created"
)
