# TectonVerse Architecture

## Overall Workflow

User Natural Language Request
+
Geoscience Data

↓

TaskSpec

↓

TectonData

↓

TectonProcess

↓

TectonVisual

↓

Scientific Figure


## Core Architecture

### TectonData

Input:

- NetCDF
- HDF5
- CSV
- VTK

Output:

- TectonData object


### TectonProcess

Input:

- TectonData
- Process specification

Output:

- Processed TectonData
- Processing history


### TectonVisual

Input:

- Processed TectonData
- Visualization specification

Output:

- PNG
- PDF
- SVG
- Figure configuration
