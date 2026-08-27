# TectonVerse

TectonVerse is an AI-native geological data processing and scientific visualization framework.

## Goal

TectonVerse aims to build a unified workflow:

Geoscience Data
→ TectonData
→ TectonProcess
→ TectonVisual
→ Publication-ready Scientific Figures

## Core Modules

### TectonData

Unified reading and management of geological data.

Supported formats in v0.1:

- NetCDF
- HDF5
- CSV
- VTK

### TectonProcess

Data selection, slicing, interpolation, coordinate processing and scientific preprocessing.

### TectonVisual

Scientific visualization with publication-oriented styles.

Initial rendering backend:

- PyGMT

Future backends:

- PyVista
- Matplotlib

## AI Interface

Natural language requests will be converted into a structured TaskSpec.

Natural Language
→ TaskSpec
→ TectonData
→ TectonProcess
→ TectonVisual

## Current Development Stage

### v0.1

Current focus:

- Define TectonData
- Define TaskSpec
- Implement NetCDF reader
- Implement CSV reader
- Implement HDF5 reader
- Implement VTK reader
- Implement data summary

## Status

TectonVerse is currently under active development.
