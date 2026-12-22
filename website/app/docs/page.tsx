import { PageShell } from "../components/PageShell";
import { CodeSnippet } from "../components/CodeSnippet";
import { SafeLink } from "../components/SafeLink";
import { StatusBadge } from "../components/StatusBadge";

const nav=[
  {id:"getting-started",label:"Getting Started"},{id:"architecture",label:"Architecture"},{id:"ai-planner",label:"AI Planner"},{id:"data",label:"TectonData"},{id:"process",label:"TectonProcess"},{id:"analysis",label:"Analysis"},{id:"visual",label:"TectonVisual"},{id:"style-engine",label:"Style & Range"},{id:"transparency",label:"Transparency"},{id:"refinement",label:"Refinement"},{id:"limits",label:"Current Limits"},{id:"api-status",label:"API Reference"},{id:"roadmap",label:"Roadmap"},
];
const readCode='import tectonverse as tecton\n\ndata = tecton.read("sample_data/real_examples/01_NOAA_NW_Pacific_temperature_2023-06-15.nc")\ndata.summary()';
const taskSpecCode=`{
  "plot_type": "map",
  "variable": "temperature_anomaly",
  "depth_km": 0,
  "focus": "high_temperature_anomaly",
  "style": "nature_like",
  "palette_preference": "auto"
}`;
const profilerCode=`{
  "variable": "temperature_anomaly",
  "unit": "deg C",
  "data_kind": "continuous",
  "min": -3.46,
  "max": 7.95,
  "crosses_zero": true
}`;
const visualCode=`tecton.plot_map(
    grid=temperature_100km,
    cmap="outputs/temperature.cpt",
    output_path="outputs/temperature_map.png",
    title="Temperature, 100 km",
    colorbar_label="Temperature (K)",
    region=None,
    style="nature_like",
)`;
const cptCode=`build_cpt(
    colors,
    vmin,
    vmax,
    output_path,
)`;
const statusRows=[
  ["tecton.read()","Available"],["data.summary()","Available"],["tecton.plot_map()","Available"],["Dynamic CPT","Available"],
  ["Natural Language Planner","Prototype Available"],["TaskSpec","Prototype Available"],["DataProfiler","Prototype Available"],["2D spatial anomaly regions","Prototype Available"],["Palette Registry / Quality Control","Prototype Available"],["Range Optimizer","Prototype Available"],["Shared non-uniform CPT","Prototype Available"],["Recommendation Transparency","Prototype Available"],["Manual range comparison","Prototype Available"],["Controlled multi-turn refinement","Prototype Available"],["Scientific revision undo","Prototype Available"],
  ["Variable selection API","In Development"],["Depth selection API","In Development"],["Region selection API","Planned / In Development"],["TectonAnalysis public API","In Development"],["Unrestricted scientific instructions","Planned"],["3D visualization","Planned"],
];

function statusTone(status:string){return status==="Available"||status==="Prototype Available"?"complete":status.includes("Development")||status.includes("development")?"next":"planned";}

export default function Docs(){return <PageShell><div className="docs-layout docs-layout-v2"><aside className="docs-side"><b>DOCUMENTATION</b>{nav.map(n=><SafeLink href={`/docs#${n.id}`} key={n.id}>{n.label}</SafeLink>)}</aside><article className="docs-content"><div className="docs-breadcrumb">TECTONVERSE / DOCUMENTATION</div><h1>Documentation</h1><p className="lead">Current APIs, real-data examples, research prototypes, and planned framework layers — separated by implementation status.</p>
  <section id="getting-started"><span className="kicker">GETTING STARTED</span><h2>Read and inspect a dataset</h2><p>The current package exposes multi-format data access through one top-level API.</p><CodeSnippet code={readCode}/></section>
  <section id="architecture"><span className="kicker">ARCHITECTURE</span><h2>AI understanding → deterministic scientific execution</h2><p>The working map prototype follows Natural Language → LLM Planner → TaskSpec → data selection → DataProfiler → 2D anomaly regions → Palette Registry / Quality Control → Range Optimizer → shared non-uniform CPT → three figures → recommendation explanation → controlled refinement → PyGMT. AI and controlled rules interpret requests and explain decisions; deterministic modules calculate scientific values and render figures.</p></section>
  <section id="ai-planner"><span className="kicker">AI PLANNER · PROTOTYPE AVAILABLE</span><div className="docs-title-status"><h2>Natural Language → TaskSpec</h2><StatusBadge tone="complete">Prototype Available</StatusBadge></div><p>The LLM identifies plot type, variable, depth, focus, style, and palette preference. It returns structured JSON and does not generate plotting code.</p><CodeSnippet code={taskSpecCode}/><div className="responsibility-grid"><div><b>LLM Planner</b><span>Intent understanding</span><span>Task planning</span><span>Structured TaskSpec</span></div><div><b>Deterministic modules</b><span>Data selection and profiling</span><span>Palette and CPT logic</span><span>PyGMT rendering</span></div></div></section>
  <section id="data"><span className="kicker">TECTONDATA · AVAILABLE</span><h2>Unified scientific data access</h2><p><code>tecton.read(path)</code> supports <code>.nc</code>, <code>.csv</code>, <code>.h5</code>, <code>.hdf5</code>, and <code>.vtk</code>.</p><div className="docs-field-grid">{["data","source","format","data_type","variables","coordinates","dimensions","units","metadata","history"].map(x=><code key={x}>{x}</code>)}</div></section>
  <section id="process"><span className="kicker">TECTONPROCESS</span><div className="docs-title-status"><h2>Deterministic transformation</h2><StatusBadge tone="next">Prototype / In Development</StatusBadge></div><p>The map workflow can apply TaskSpec-driven variable, time, depth and map-extent selection with xarray. Explicit interface selections override planner suggestions. Formal public APIs such as <code>tecton.select_variable(...)</code>, <code>tecton.select_depth(...)</code>, and <code>tecton.select_region(...)</code> remain in development and should not yet be treated as runnable public functions.</p></section>
  <section id="analysis"><span className="kicker">TECTONANALYSIS · PROTOTYPE AVAILABLE</span><div className="docs-title-status"><h2>Statistics and coherent spatial anomalies</h2><StatusBadge tone="complete">Spatial Analysis Prototype</StatusBadge></div><p>The current profiler reports variable, unit, data kind, minimum, maximum, mean, standard deviation, zero crossing, and unique count. The example below summarizes the focused NOAA temperature-anomaly case; the values are approximate. The 2D anomaly analyzer separately reports high- and low-value region counts, centers, latitude/longitude bounds, cell counts, peak values, means, and spatial patterns.</p><CodeSnippet code={profilerCode}/><p>Statistical extremes, spatially continuous anomalies, and geological interpretation are different evidence levels. Geological causes remain hypotheses requiring independent validation. Gradient, profile, and broader regional-statistics APIs remain future work.</p></section>
  <section id="visual"><span className="kicker">TECTONVISUAL · AVAILABLE</span><h2>Current map API</h2><CodeSnippet code={visualCode}/><div className="parameter-list"><span><code>grid</code><b>2D xarray.DataArray</b></span><span><code>cmap</code><b>GMT CPT path</b></span><span><code>output_path</code><b>Figure output path</b></span><span><code>title</code><b>Optional title</b></span><span><code>colorbar_label</code><b>Optional colorbar label</b></span><span><code>region</code><b>[west, east, south, north]</b></span><span><code>style</code><b>default · nature_like · cns_like</b></span></div><p>If <code>region</code> is <code>None</code>, longitude and latitude limits are inferred from the grid. The current map renderer supports PNG output and configurable DPI, with contour lines from the selected source grid, a separate colorbar, and high-contrast coastlines drawn above the raster.</p></section>
  <section id="style-engine"><span className="kicker">STYLE + RANGE ENGINE · PROTOTYPE AVAILABLE</span><h2>One shared scientific mapping for three candidates</h2><p>Palette Selector creates a scientifically suitable pool. Palette Quality Control and diversity adjustment select three non-redundant candidates. Range Optimizer then creates one shared numeric range, breakpoint list, and color-position list; each candidate receives its own non-uniform CPT while retaining identical map geometry and presentation.</p><CodeSnippet code={cptCode}/><p>In the real NOAA absolute-temperature example, <code>thermal</code>, <code>solar</code>, and <code>navia</code> were selected. For signed NOAA and EarthScope anomalies, the validated comparison includes <code>vik</code>, <code>cork</code>, and project-curated <code>CNS C04</code>. The cpt-city registry uses complete sampled color tables and category-priority screening, not a newly trained language model or fixed universal weights. Actual candidates depend on the data and checks.</p></section>
  <section id="transparency"><span className="kicker">RECOMMENDATION TRANSPARENCY · PROTOTYPE AVAILABLE</span><h2>Existing evidence, not an invented AI score</h2><p>The recommendation view reports Palette Selector scientific compatibility, Palette Quality Control results, and diversity adjustment separately. Color Advice shows the raw range, robust background range, final display range, Range Optimizer strategy, breakpoints, color positions, interval color allocation, and anomaly influence. Technical details expose the full parameters.</p></section>
  <section id="refinement"><span className="kicker">CONTROLLED MULTI-TURN REFINEMENT · PROTOTYPE AVAILABLE</span><h2>Classify, validate, recompute, record, undo</h2><p>Supported rules distinguish presentation edits from palette, range, focus, and data-selection requests. The controller reuses cached data and anomaly evidence where valid and recomputes only dependent modules. Every scientific round records what changed, what was recomputed, and the previous state.</p><div className="responsibility-grid"><div><b>Supported prototype examples</b><span>Emphasize high or low anomalies</span><span>Reorder the three screened palettes warmer / cooler</span><span>Adjust a display range</span><span>Edit title, coastline, borders, font, colorbar, or resolution</span></div><div><b>Validation behavior</b><span>Reject unsupported or ambiguous requests</span><span>Reject 0 K as the center of an absolute temperature field</span><span>Keep values in source data when display bounds change</span><span>Undo the latest scientific refinement</span></div></div></section>
  <section id="limits"><span className="kicker">CURRENT LIMITS</span><h2>Research prototype boundaries</h2><p>The AI App is a public Streamlit research prototype at <a href="https://tectonverse-ai.streamlit.app/" target="_blank" rel="noopener noreferrer">tectonverse-ai.streamlit.app</a>. Scientific refinement uses controlled rules rather than unrestricted language understanding. The active AI demonstration focuses on two-dimensional NetCDF map fields; sections, 3D visualization, and complete AI integration across every supported data format remain planned. The backend test suite passed 73 tests in the latest local run. This verifies software behavior, not scientific validity. Source data and citations for all five reviewer examples are listed in the figure atlas.</p></section>
  <section id="api-status"><span className="kicker">API REFERENCE</span><h2>Implementation status</h2><div className="api-status-table">{statusRows.map(([api,status])=><div key={api}><code>{api}</code><StatusBadge tone={statusTone(status)}>{status}</StatusBadge></div>)}</div></section>
  <section id="roadmap"><span className="kicker">ROADMAP</span><h2>What remains next</h2><p>Formal TectonProcess selectors, public TectonAnalysis APIs, broader scientific-refinement language, additional map types, sections, profiles, scatter plots, 3D visualization, PyVista / ParaView, QGIS integration, and PDF / SVG workflows remain in development or planned.</p></section>
</article><aside className="docs-toc"><b>ON THIS PAGE</b>{nav.map(n=><SafeLink href={`/docs#${n.id}`} key={n.id}>{n.label}</SafeLink>)}</aside></div></PageShell>}
