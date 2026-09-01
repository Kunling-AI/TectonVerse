import numpy as np
import pyvista as pv


x = np.arange(
    0,
    10
)

y = np.arange(
    0,
    10
)

z = np.arange(
    0,
    5
)


grid = pv.ImageData()


grid.dimensions = (
    len(x),
    len(y),
    len(z)
)


values = np.random.random(
    grid.n_points
)


grid[
    "temperature"
] = values


grid.save(
    "sample_data/sample.vtk"
)


print(
    "sample.vtk created"
)
