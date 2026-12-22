import { Braces, FileSpreadsheet, Files, Network } from "lucide-react";

export const dataFormats = [
  {
    icon: Network, name: "NetCDF", status: "Supported", tone: "complete", backend: "xarray",
    description: "Multidimensional scientific grid data.",
    capabilities: ["Variables", "Coordinates", "Dimensions", "Units", "Metadata"],
    uses: ["Geophysical models", "Temperature fields", "Velocity models", "Multidimensional grids"],
  },
  {
    icon: FileSpreadsheet, name: "CSV", status: "Supported", tone: "complete", backend: "pandas",
    description: "Observation and tabular geoscience data.",
    capabilities: ["Columns", "Rows", "Coordinate-like fields", "Tabular variables"],
    uses: ["Earthquake catalogs", "Observation stations", "Experimental data", "Point measurements"],
  },
  {
    icon: Files, name: "HDF5", status: "Basic Support", tone: "basic", backend: "h5py",
    description: "Large-scale hierarchical scientific data.",
    capabilities: ["Groups", "Datasets", "Dataset paths", "Shape", "Dtype", "Metadata"],
    note: "Current HDF5 support focuses on structural inspection and dataset access. Automatic geological semantic interpretation will be added later.",
  },
  {
    icon: Braces, name: "VTK", status: "Basic Support", tone: "basic", backend: "PyVista",
    description: "3D scientific mesh and simulation data.",
    capabilities: ["Point arrays", "Cell arrays", "Number of points", "Number of cells", "Bounds", "Dataset type"],
    uses: ["3D geological models", "Numerical simulations", "Meshes", "Volume data"],
  },
];

export const schemaFields = [
  ["data", "Underlying scientific data object"], ["source", "Original file source"],
  ["format", "NetCDF / CSV / HDF5 / VTK"], ["data_type", "grid / table / hierarchical / mesh"],
  ["variables", "Scientific variables"], ["coordinates", "Spatial or temporal coordinates"],
  ["dimensions", "Dimension names and sizes"], ["units", "Physical units"],
  ["metadata", "Format-specific metadata"], ["history", "Processing and provenance records"],
];
