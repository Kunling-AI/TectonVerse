"use client";
import { motion } from "framer-motion";
import { Bot, BrainCircuit, Database, Eye, FileJson2, FileOutput, FlaskConical, GitCompareArrows, Layers3, MessageSquareText, Play, RefreshCw, SlidersHorizontal, SwatchBook } from "lucide-react";
import { StatusBadge } from "./StatusBadge";
import { SafeLink } from "./SafeLink";

const stages=[
  {icon:MessageSquareText,name:"Natural Language",sub:"Scientific intent input",status:"Prototype Available",tone:"complete"},
  {icon:Bot,name:"LLM Task Planner",sub:"Intent understanding and planning",status:"Prototype Available",tone:"complete"},
  {icon:FileJson2,name:"TaskSpec",sub:"Structured workflow specification",status:"Prototype Available",tone:"complete"},
  {icon:Play,name:"Workflow Executor",sub:"Map workflow orchestration",status:"Prototype / Partial",tone:"next"},
  {icon:Database,name:"TectonData",sub:"Unified data representation",status:"MVP Available",tone:"complete",href:"/data"},
  {icon:SlidersHorizontal,name:"TectonProcess",sub:"Deterministic transformation",status:"In Development",tone:"next",href:"/process"},
  {icon:FlaskConical,name:"TectonAnalysis",sub:"Profiling + 2D anomaly regions",status:"Spatial Analysis Prototype",tone:"complete",href:"/analysis"},
  {icon:SwatchBook,name:"Palette Registry / QC",sub:"Science fit, quality and diversity",status:"Prototype Available",tone:"complete",href:"/visual"},
  {icon:SlidersHorizontal,name:"Range Optimizer",sub:"Shared non-uniform color mapping",status:"Prototype Available",tone:"complete",href:"/visual"},
  {icon:GitCompareArrows,name:"Candidate Generator",sub:"Three fair, comparable figures",status:"Prototype Available",tone:"complete",href:"/visual"},
  {icon:Eye,name:"Recommendation Transparency",sub:"Scores, range and anomaly evidence",status:"Prototype Available",tone:"complete",href:"/visual"},
  {icon:RefreshCw,name:"Refinement Controller",sub:"Validate, recompute, audit, undo",status:"Controlled Prototype",tone:"complete",href:"/tutorials/refine-figure"},
  {icon:BrainCircuit,name:"Scientific Style Engine",sub:"Presets, CPT and map appearance",status:"Prototype Available",tone:"complete",href:"/visual"},
  {icon:Layers3,name:"TectonVisual",sub:"Publication-oriented rendering",status:"Explainable Map Prototype",tone:"complete",href:"/visual"},
];
export function FrameworkArchitecture(){return <div className="framework-architecture framework-architecture-v2">
  <div className="framework-input-strip"><div><Database size={18}/><span><b>Geoscience Data</b><small>AI map demo currently focuses on 2D NetCDF fields</small></span></div><div><Bot size={18}/><span><b>AI understanding layer</b><small>Planning, controlled request classification, and explanation</small></span><StatusBadge tone="complete">Prototype</StatusBadge></div></div>
  <div className="responsibility-boundary"><div><b>AI / controlled rules</b><span>Interpret intent · classify revisions · explain decisions</span></div><div><b>Deterministic scientific modules</b><span>Statistics · anomaly regions · scores · range · CPT · PyGMT rendering</span></div></div>
  <div className="core-flow architecture-long-flow">{stages.map((item,index)=><div key={item.name}>{item.href?<SafeLink href={item.href} className="architecture-stage-link" aria-label={`Open ${item.name}`}><Stage item={item} index={index}/></SafeLink>:<Stage item={item} index={index}/>} {index<stages.length-1&&<FlowArrow/>}</div>)}</div>
  <FlowArrow/><div className="render-output"><div className="backend-primary"><b>PyGMT</b><span>Integrated rendering backend</span><StatusBadge tone="complete">Integrated</StatusBadge></div><div className="future-backends"><span>FUTURE</span><b>PyVista</b><b>ParaView</b><b>QGIS</b></div></div><FlowArrow/><div className="output-card"><FileOutput size={20}/><div><b>Scientific Figures</b><span>PNG available · PDF / SVG planned</span></div><StatusBadge tone="complete">Configurable DPI</StatusBadge></div>
 </div>}
function Stage({item,index}:{item:typeof stages[number];index:number}){return <motion.div className="core-node" initial={{opacity:0,y:10}} whileInView={{opacity:1,y:0}} viewport={{once:true}} transition={{delay:index*.045}} whileHover={{y:item.href?-3:0}}><div className="core-icon"><item.icon size={21}/></div><div><b>{item.name}</b><span>{item.sub}</span></div><StatusBadge tone={item.tone}>{item.status}</StatusBadge></motion.div>}
function FlowArrow(){return <div className="flow-arrow" aria-hidden="true"><i/><span>↓</span></div>}
