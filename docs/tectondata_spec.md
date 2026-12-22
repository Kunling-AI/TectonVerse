# Data abstraction

`tectonverse.data.read()` dispatches by file suffix and returns a `TectonData`
container with the source, format, data type, data object, metadata and history.
NetCDF is the implemented input for the AI map workflow; CSV, HDF5 and VTK readers
remain separate library capabilities. Optional readers are imported lazily.

The map workflow works on an xarray `DataArray`. Latitude/longitude aliases
(`latitude/lat/y`, `longitude/lon/x`) are standardized for map rendering. Depth/time
selection precedes candidate generation. Candidate generation requires a 2D
field and preserves the original scientific values; display resampling has a
separate provenance record. Missing coverage is retained in scientific analysis.
