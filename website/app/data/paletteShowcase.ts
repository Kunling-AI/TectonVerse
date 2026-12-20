export type PaletteExample = {
  id: string;
  label: string;
  field: string;
  source: string;
  unit: string;
  mode: "Sequential" | "Diverging";
  rationale: string;
  limitation: string;
  palettes: {
    name: string;
    id: string;
    origin: string;
    image: string;
    colors: string[];
    role: string;
  }[];
};

const thermal = ["#042333", "#17337A", "#553B9D", "#814F8F", "#AF5F82", "#DE7065", "#F99242", "#F9C441", "#E8FA5B"];
const solar = ["#331418", "#5A2023", "#812C22", "#9F4419", "#B66313", "#C78616", "#D4AB23", "#DDD236", "#E1FD4B"];
const navia = ["#031327", "#073966", "#1B608F", "#2F798B", "#408A80", "#59A072", "#87C269", "#D1E39F", "#FCF4D9"];
const batlow = ["#011959", "#114360", "#226061", "#4D734D", "#828232", "#BF9035", "#F19D6B", "#FDB4B4", "#FACCFA"];
const vik = ["#001261", "#034481", "#2F7DA6", "#92BDD2", "#ECE6E1", "#DCAB8F", "#C37243", "#942F06", "#590008"];
const cork = ["#2C194C", "#284B7E", "#567FA6", "#9DB4CC", "#E6EDEC", "#A8C5A7", "#5D935D", "#20631E", "#0F2903"];
const cns = ["#2C6DB2", "#F2F2F2", "#D9822B"];
const viridis = ["#440154", "#414487", "#2A788E", "#22A884", "#7AD151", "#FDE725"];

export const paletteExamples: PaletteExample[] = [
  {
    id: "sst", label: "Sea-surface temperature", field: "NOAA OISST v2.1 · 15 Jun 2023 · absolute SST", source: "NOAA OISST v2.1", unit: "°C", mode: "Sequential",
    rationale: "Absolute temperature is a continuous field. Temperature-related CPT sources receive a category priority, while a compatible general sequential palette stays in the comparison.",
    limitation: "Color emphasizes gradients; it does not establish a statistically unusual region by itself.",
    palettes: [
      {name: "thermal", id: "cptcity_cmocean_thermal", origin: "cmocean / cpt-city", image: "/images/real-data/noaa-sst-thermal.png", colors: thermal, role: "Temperature-oriented candidate"},
      {name: "solar", id: "cptcity_cmocean_solar", origin: "cmocean / cpt-city", image: "/images/real-data/noaa-sst-solar.png", colors: solar, role: "Warm sequential alternative"},
      {name: "navia", id: "cptcity_fc_navia", origin: "Scientific Colour Maps / cpt-city", image: "/images/real-data/noaa-sst-navia.png", colors: navia, role: "General sequential comparison"},
    ],
  },
  {
    id: "sst-anomaly", label: "Temperature anomaly", field: "NOAA OISST v2.1 · 15 Jun 2023 · SST departure", source: "NOAA OISST v2.1", unit: "°C departure", mode: "Diverging",
    rationale: "Positive and negative departures require a meaningful center. The selector screens out one-direction sequential scales and compares diverging options on one shared numeric mapping.",
    limitation: "CNS C04 is a project-curated literature-informed comparison, not an official journal palette.",
    palettes: [
      {name: "vik", id: "cptcity_fc_vik", origin: "Scientific Colour Maps / cpt-city", image: "/images/real-data/noaa-anomaly-vik.png", colors: vik, role: "Balanced signed-field candidate"},
      {name: "cork", id: "cptcity_fc_cork", origin: "Scientific Colour Maps / cpt-city", image: "/images/real-data/noaa-anomaly-cork.png", colors: cork, role: "Alternative hue contrast"},
      {name: "CNS C04", id: "cns_c04", origin: "Project-curated anchors", image: "/images/real-data/noaa-anomaly-cns-c04.png", colors: cns, role: "Literature-informed comparison"},
    ],
  },
  {
    id: "velocity", label: "Absolute seismic velocity", field: "EarthScope FWEA18 · Vsv · 100 km", source: "EarthScope FWEA18", unit: "km/s", mode: "Sequential",
    rationale: "Absolute shear-wave speed has magnitude but no signed zero. Sequential candidates preserve its ordered numerical structure, including a general reference palette.",
    limitation: "A palette cannot turn spatial variation into a geological interpretation without independent evidence.",
    palettes: [
      {name: "viridis", id: "viridis", origin: "Reference sequential palette", image: "/images/real-data/earthscope-vsv-viridis.png", colors: viridis, role: "Uniform reference"},
      {name: "solar", id: "cptcity_cmocean_solar", origin: "cmocean / cpt-city", image: "/images/real-data/earthscope-vsv-solar.png", colors: solar, role: "Warm comparison"},
      {name: "batlow", id: "cptcity_fc_batlow", origin: "Scientific Colour Maps / cpt-city", image: "/images/real-data/earthscope-vsv-batlow.png", colors: batlow, role: "Perceptual comparison"},
    ],
  },
  {
    id: "velocity-anomaly", label: "Velocity perturbation", field: "EarthScope ASIA2024 · dVs · 110 km", source: "EarthScope ASIA2024", unit: "% perturbation", mode: "Diverging",
    rationale: "A signed velocity perturbation needs opposite directions around its reference. These three candidates compare the same depth slice and scientific range.",
    limitation: "The mapped deviations need tectonic and resolution context before assigning a cause.",
    palettes: [
      {name: "vik", id: "cptcity_fc_vik", origin: "Scientific Colour Maps / cpt-city", image: "/images/real-data/earthscope-dvs-vik.png", colors: vik, role: "Balanced signed-field candidate"},
      {name: "cork", id: "cptcity_fc_cork", origin: "Scientific Colour Maps / cpt-city", image: "/images/real-data/earthscope-dvs-cork.png", colors: cork, role: "Alternative hue contrast"},
      {name: "CNS C04", id: "cns_c04", origin: "Project-curated anchors", image: "/images/real-data/earthscope-dvs-cns-c04.png", colors: cns, role: "Literature-informed comparison"},
    ],
  },
];
