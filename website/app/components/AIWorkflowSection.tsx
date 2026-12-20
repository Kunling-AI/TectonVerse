"use client";

import { motion } from "framer-motion";
import { ArrowUpRight, BrainCircuit, Braces, ChartNoAxesCombined, Palette, Sparkles } from "lucide-react";

const appUrl = "https://tectonverse-ai.streamlit.app/";
const flow = [
  { icon: Sparkles, label: "Prompt" },
  { icon: Braces, label: "TaskSpec" },
  { icon: ChartNoAxesCombined, label: "Analysis" },
  { icon: Palette, label: "Candidates" },
  { icon: BrainCircuit, label: "Explain & refine" },
];

const capabilities = [
  "NetCDF upload",
  "LLM-generated TaskSpec",
  "Data profiling",
  "Spatial anomaly regions",
  "Shared non-uniform CPT",
  "Recommendation transparency",
  "Controlled multi-turn refinement",
];

export function AIWorkflowSection() {
  return <section className="section-pad ai-app-section">
    <motion.div className="ai-app-panel" initial={{ opacity: 0, y: 16 }} whileInView={{ opacity: 1, y: 0 }} viewport={{ once: true }}>
      <div className="ai-app-copy">
        <span className="kicker">PUBLIC AI WORKFLOW · PROTOTYPE AVAILABLE</span>
        <h3>Natural-language scientific visualization.</h3>
        <p>Describe the geoscience figure you want. TectonVerse converts the request into a TaskSpec, analyzes the field deterministically, renders three comparable candidates, explains the recommendation, and accepts controlled follow-up revisions.</p>
        <div className="ai-app-capabilities">{capabilities.map((item) => <span key={item}>{item}</span>)}</div>
        <a href={appUrl} className="button primary ai-launch" target="_blank" rel="noopener noreferrer" aria-label="Launch the public TectonVerse AI App in a new tab">Launch AI App <ArrowUpRight size={16}/></a>
        <small>Open the public Streamlit research prototype in a new tab.</small>
      </div>
      <div className="ai-workflow-mini" aria-label="Prompt to scientific figure workflow">
        {flow.map((item, index) => <div className="ai-flow-fragment" key={item.label}>
          <span><item.icon size={18}/><b>{item.label}</b></span>
          {index < flow.length - 1 && <i>→</i>}
        </div>)}
        <div className="ai-responsibility-note"><b>AI / controlled rules</b><span>intent understanding · task planning · request classification · explanation</span><b>Deterministic modules</b><span>statistics · anomaly regions · scores · range values · CPT · rendering</span></div>
      </div>
    </motion.div>
  </section>;
}
