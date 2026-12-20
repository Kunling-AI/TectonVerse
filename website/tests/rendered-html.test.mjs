import assert from "node:assert/strict";
import {readFile,stat} from "node:fs/promises";
import test from "node:test";

async function render(pathname="/"){
  const workerUrl=new URL("../dist/server/index.js",import.meta.url);
  workerUrl.searchParams.set("test",`${process.pid}-${Date.now()}-${pathname}`);
  const {default:worker}=await import(workerUrl.href);
  return worker.fetch(new Request(`http://localhost${pathname}`,{headers:{accept:"text/html"}}),{ASSETS:{fetch:async()=>new Response("Not found",{status:404})}},{waitUntil(){},passThroughOnException(){}});
}

test("renders the reviewer homepage with real-data navigation",async()=>{
  const response=await render();assert.equal(response.status,200);
  const html=await response.text();
  for(const marker of ["Earth data","NOAA OISST","EarthScope EMC","cpt-city","73","/gallery","/tutorials","/tectonverse-logo.svg"]) assert.match(html,new RegExp(marker,"i"));
  assert.match(html,/href="https:\/\/tectonverse-ai.streamlit.app\/"[^>]*>Open AI app/i);
  assert.match(html,/Public Streamlit research prototype/i);
});

test("renders the real-data atlas and current methods",async()=>{
  for(const[pathname,markers]of [
    ["/gallery",["NOAA","EarthScope","temperature_anomaly","velocity_anomaly","Scientific citation"]],
    ["/visual",["Three palettes","vik","cork","CNS C04","category priorit"]],
    ["/docs",["73 tests","thermal","solar","navia"]],
    ["/tutorials",["REAL NOAA EXAMPLE","EarthScope velocity perturbation"]],
    ["/tutorials/first-visualization",["NOAA OISST","cmocean thermal"]],
    ["/tutorials/natural-language-scientific-figure",["temperature-anomaly map","1971"]],
    ["/tutorials/refine-figure",["ASIA2024","110 km","Restore the previous"]],
  ]){const response=await render(pathname);assert.equal(response.status,200,pathname);const html=await response.text();for(const marker of markers)assert.match(html,new RegExp(marker,"i"),`${pathname}: ${marker}`);}
});

test("includes all five source-backed map assets and a real logo",async()=>{
 const source=await readFile(new URL("../app/data/realExamples.ts",import.meta.url),"utf8");
 for(const id of ["sst","sst-anomaly","japan","vsv","dvs"])assert.match(source,new RegExp(`id:"${id}"`));
 for(const name of ["noaa-sst-thermal.png","noaa-anomaly-vik.png","noaa-japan-vik.png","earthscope-vsv-viridis.png","earthscope-dvs-vik.png"]){const asset=await stat(new URL(`../public/images/real-data/${name}`,import.meta.url));assert.ok(asset.size>100_000,name);}
 const logo=await readFile(new URL("../public/tectonverse-logo.svg",import.meta.url),"utf8");assert.match(logo,/Tecton/);
});

test("shows the palette study and evidence-led tutorial covers",async()=>{
 const visual=await(await render("/visual")).text();
 for(const marker of ["One field. Three defensible ways","Sea-surface temperature","Temperature anomaly","Absolute seismic velocity","Velocity perturbation","cptcity_cmocean_thermal","WHY THESE THREE"]){assert.match(visual,new RegExp(marker,"i"),marker);}
 const tutorials=await(await render("/tutorials")).text();
 for(const marker of ["NOAA absolute temperature","NOAA temperature anomaly","EarthScope velocity perturbation","noaa-sst-thermal.png","REAL FIGURE"]){assert.match(tutorials,new RegExp(marker,"i"),marker);}
 const detail=await(await render("/tutorials/raster-contour-overlay")).text();
 for(const marker of ["EarthScope ASIA2024","REAL FIGURE EVIDENCE","Open the full walkthrough"]){assert.match(detail,new RegExp(marker,"i"),marker);}
 for(const name of ["earthscope-vsv-solar.png","earthscope-vsv-batlow.png"]){const asset=await stat(new URL(`../public/images/real-data/${name}`,import.meta.url));assert.ok(asset.size>100_000,name);}
});

test("tutorial catalog contains only current NetCDF map workflows",async()=>{
 const catalog=await(await render("/tutorials")).text();
 for(const marker of ["Inspect a NetCDF Dataset","Render a Scientific Raster Map","Read Raster and Contour Overlays","Read Coastlines and Geographic Context","Compare Scientific Color Palettes","Inspect the AI TaskSpec"]){assert.match(catalog,new RegExp(marker,"i"),marker);}
 for(const removed of ["CSV Earthquake","HDF5 Scientific","VTK Geological","Sections &amp; Profiles","3D &amp; Advanced","Plot Earthquake Epicenters","Coming Soon","WORKFLOW CONCEPT"]){assert.doesNotMatch(catalog,new RegExp(removed,"i"),removed);}
 for(const slug of ["csv-earthquake-catalog","inspect-hdf5","read-vtk","contour-map","earthquake-map","depth-slice","geological-section","vtk-3d-model","prompt-to-map"]){const response=await render(`/tutorials/${slug}`);assert.equal(response.status,404,slug);}
});
