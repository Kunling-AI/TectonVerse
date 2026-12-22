export const developmentModules = [
  {
    name: "TectonData", status: "MVP Available", tone: "complete", href:"/data",
    description: "Unified geological data representation and multi-format I/O.",
    items: ["NetCDF · CSV · HDF5 · VTK", "tecton.read(...) available", "data.summary() available", "Validated with real NOAA and EarthScope NetCDF cases"],
  },
  {
    name: "TectonProcess", status: "Prototype / In Development", tone: "next", href:"/process",
    description: "Deterministic scientific preprocessing and transformation.",
    items: ["TaskSpec-driven variable selection", "TaskSpec-driven depth selection", "Formal selector API in development", "Region · interpolation planned"],
  },
  {
    name: "TectonAnalysis", status: "Spatial Analysis Prototype", tone: "complete", href:"/analysis",
    description: "Deterministic profiling and two-dimensional anomaly-region analysis.",
    items: ["DataProfiler available", "High / low coherent regions", "Location · extent · cells · values", "Gradient · profiles planned"],
  },
  {
    name: "TectonVisual", status: "Explainable Map Prototype", tone: "complete", href:"/visual",
    description: "Publication-oriented comparison, recommendation, and refinement.",
    items: ["Three shared-scale candidates", "Non-uniform CPT + Color Advice", "Manual range comparison", "Controlled refinement + undo"],
  },
];

export const mvpChecklist = ["Unified Python package structure", "TectonData object", "tecton.read()", "NetCDF Reader", "CSV Reader", "HDF5 Basic Reader", "VTK Basic Reader", "Real NetCDF case studies", "data.summary()", "pytest validation"];
export const nextData = ["Improved metadata normalization", "Missing-value statistics", "Data range summary", "More robust coordinate detection", "More complete HDF5 schema mapping", "Additional VTK variants"];
