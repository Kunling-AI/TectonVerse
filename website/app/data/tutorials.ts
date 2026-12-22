export type TutorialCategory = "getting-started" | "maps" | "ai";
export type TutorialStatus = "Available" | "Available Foundation" | "Prototype Available";

export type Tutorial = {
  title: string;
  slug: string;
  category: TutorialCategory;
  tags: string[];
  description: string;
  status: TutorialStatus;
  learn: string[];
  steps: string[];
};

export const tutorialCategories = [
  { id: "getting-started" as const, label: "Getting Started", short: "Getting Started", description: "Begin with a real NetCDF grid and inspect the field that will be mapped." },
  { id: "maps" as const, label: "Scientific Maps", short: "Maps", description: "Read the raster, contour, coastline and palette decisions in the current two-dimensional PyGMT output." },
  { id: "ai" as const, label: "AI-assisted Workflows", short: "AI", description: "Follow the current path from a scientific request to a structured TaskSpec, comparable candidates and controlled figure revisions." },
];

export const tutorials: Tutorial[] = [
  {
    title: "Your First TectonVerse Scientific Map", slug: "first-visualization", category: "getting-started", tags: ["Featured", "NetCDF", "PyGMT"],
    description: "Real NOAA OISST NetCDF → sea-surface temperature → palette screening → three comparable PyGMT maps.", status: "Available",
    learn: ["Load a real NOAA OISST NetCDF excerpt", "Understand a shared scientific color scale", "Compare thermal, solar and navia outputs"],
    steps: ["Choose the NOAA sea-surface temperature example.", "Select temperature at the sea surface and describe the desired map.", "Compare the three rendered figures and record the chosen palette."],
  },
  {
    title: "Inspect a NetCDF Dataset", slug: "read-netcdf", category: "getting-started", tags: ["NetCDF", "Variables", "Coordinates"],
    description: "Inspect the variables, coordinates, dimensions and units in a real NOAA or EarthScope grid before plotting.", status: "Available Foundation",
    learn: ["Identify a field and its physical units", "Check longitude, latitude and available depth or time levels", "Connect the selected field to a two-dimensional map"],
    steps: ["Upload a NetCDF file or choose a real-data example in the Streamlit app.", "Inspect the available variable and coordinate selectors; choose the desired depth or time where applicable.", "Verify units and the geographic extent before generating candidate maps."],
  },
  {
    title: "Render a Scientific Raster Map", slug: "raster-map", category: "maps", tags: ["NetCDF", "Map", "PyGMT"],
    description: "Render a selected two-dimensional temperature or velocity grid with a labeled colorbar and consistent map frame.", status: "Prototype Available",
    learn: ["Choose a continuous field", "Read its numeric color scale", "Compare map candidates on one geographic layout"],
    steps: ["Choose a NOAA temperature or EarthScope velocity NetCDF example.", "Select the variable and depth or time, then run Analyze & Generate Figures.", "Compare the three candidates: they share the scientific field, range and map geometry."],
  },
  {
    title: "Read Raster and Contour Overlays", slug: "raster-contour-overlay", category: "maps", tags: ["Raster", "Contours", "Units"],
    description: "Inspect quantitative contours drawn from the selected grid above the colored field.", status: "Prototype Available",
    learn: ["Distinguish data contours from geographic boundaries", "Read contour labels in the field's units", "Check line visibility against the palette"],
    steps: ["Generate a NOAA or EarthScope map from its original NetCDF grid.", "Read the labeled contour levels in the variable's scientific units.", "Inspect the coastline and contour contrast without treating line crossings as a scientific boundary."],
  },
  {
    title: "Read Coastlines and Geographic Context", slug: "map-context", category: "maps", tags: ["Map", "Coastlines", "PyGMT"],
    description: "Use coastlines, borders, coordinates and a map frame to locate a gridded result geographically.", status: "Prototype Available",
    learn: ["Locate the map extent", "Separate coastlines from data contours", "Adjust permitted line styling during figure revision"],
    steps: ["Open a generated NOAA or EarthScope candidate map.", "Use longitude and latitude labels to identify the study region; inspect coastlines and borders drawn above the raster.", "If needed, select a candidate and request a validated coastline or border style change."],
  },
  {
    title: "Compare Scientific Color Palettes", slug: "cns-colormap", category: "maps", tags: ["Palette", "cpt-city", "CNS study"],
    description: "Compare complete cpt-city color tables and a project-curated literature-informed scheme on one scientific scale.", status: "Prototype Available",
    learn: ["Match sequential palettes to absolute fields", "Match diverging palettes to signed anomalies", "Inspect palette provenance and limitations"],
    steps: ["Choose a real NetCDF example and inspect whether the selected field is absolute or signed.", "Read the visible recommendation trace, including incompatible palette classes and reasons for the three candidates.", "Compare the figures on their shared range; select a palette without changing the scientific data."],
  },
  {
    title: "Natural Language → Scientific Figure", slug: "natural-language-scientific-figure", category: "ai", tags: ["AI", "TaskSpec", "PyGMT"],
    description: "From a geoscience prompt to an AI-planned, deterministically analyzed PyGMT visualization.", status: "Prototype Available",
    learn: ["Translate scientific intent into TaskSpec", "Separate AI planning from deterministic execution", "Generate and compare three rendered palette candidates"],
    steps: ["Choose the NOAA temperature-anomaly example.", "Describe the scientific aim in English and review the structured request.", "Inspect the three diverging candidate maps and their shared numeric scale."],
  },
  {
    title: "Inspect the AI TaskSpec", slug: "natural-language-taskspec", category: "ai", tags: ["AI", "TaskSpec", "Planner"],
    description: "See how the planner converts a plotting request into structured scientific intent before deterministic execution.", status: "Prototype Available",
    learn: ["Review the recognized variable and level", "Separate requested scientific focus from rendering style", "Understand why the plan is validated before drawing"],
    steps: ["Upload a NetCDF grid and write a request that names the field and scientific focus.", "Run the analysis and expand the available TaskSpec or recommendation trace.", "Confirm the variable, slice and focus before comparing the generated maps."],
  },
  {
    title: "Refine a Scientific Figure with Natural Language", slug: "refine-figure", category: "ai", tags: ["AI", "Refinement", "Revision"],
    description: "Refine a real EarthScope velocity map through validated display edits, visible revision history and rollback.", status: "Prototype Available",
    learn: ["Separate scientific and presentation requests", "Reuse cached data and anomaly evidence", "Inspect changed parameters and restore a previous version"],
    steps: ["Choose an EarthScope velocity candidate.", "Request a supported presentation edit such as a shorter title or thinner border.", "Review the changed display parameters, unchanged scientific state and version history; restore the prior version if needed."],
  },
];

export function getTutorial(slug: string) { return tutorials.find((tutorial) => tutorial.slug === slug); }
