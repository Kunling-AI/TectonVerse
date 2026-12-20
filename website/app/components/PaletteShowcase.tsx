"use client";

import { useState } from "react";
import Image from "next/image";
import { ArrowUpRight, ChevronRight } from "lucide-react";
import { paletteExamples } from "../data/paletteShowcase";

export function PaletteShowcase() {
  const [exampleIndex, setExampleIndex] = useState(0);
  const [paletteIndex, setPaletteIndex] = useState(0);
  const example = paletteExamples[exampleIndex];
  const palette = example.palettes[paletteIndex];
  const gradient = (colors: string[]) => `linear-gradient(90deg, ${colors.map((color, index) => `${color} ${Math.round(index / (colors.length - 1) * 100)}%`).join(", ")})`;

  return <section className="palette-showcase" aria-labelledby="palette-showcase-title">
    <div className="palette-showcase-heading"><div><span className="atlas-kicker">INTERACTIVE PALETTE STUDY / REAL MAP OUTPUTS</span><h2 id="palette-showcase-title">One field. Three defensible ways to see it.</h2><p>Explore actual candidate maps from the current prototype. Switch the data type, then compare the selected CPT, its source and the reasoning behind the match.</p></div><span className="palette-showcase-count">04 <small>FIELD TYPES</small></span></div>
    <div className="palette-scenario-tabs" role="tablist" aria-label="Choose a scientific field">{paletteExamples.map((item,index)=><button key={item.id} type="button" role="tab" id={`palette-tab-${item.id}`} aria-selected={index===exampleIndex} aria-controls="palette-study-panel" className={index===exampleIndex?"active":""} onClick={()=>{setExampleIndex(index);setPaletteIndex(0)}}><span>0{index+1}</span>{item.label}</button>)}</div>
    <div className="palette-study-grid" id="palette-study-panel" role="tabpanel" aria-labelledby={`palette-tab-${example.id}`}>
      <div className="palette-study-left"><div className="palette-study-meta"><span>{example.mode.toUpperCase()} FIELD</span><b>{example.field}</b><small>{example.source} · {example.unit}</small></div>
        <div className="palette-study-selection"><span className="palette-small-label">SELECT A CANDIDATE</span>{example.palettes.map((item,index)=><button type="button" key={item.id} className={`palette-option ${index===paletteIndex?"active":""}`} aria-pressed={index===paletteIndex} onClick={()=>setPaletteIndex(index)}><div className="palette-option-top"><span>0{index+1} / {item.name}</span><ChevronRight size={16}/></div><span className="palette-ramp" style={{background:gradient(item.colors)}}/><small>{item.role} · {item.origin}</small></button>)}</div>
        <div className="palette-study-reason"><span className="palette-small-label">WHY THESE THREE?</span><p>{example.rationale}</p><small>{example.limitation}</small></div>
      </div>
      <figure className="palette-study-map"><div className="palette-study-map-head"><div><span>RENDERED OUTPUT / CANDIDATE 0{paletteIndex+1}</span><strong>{palette.name}</strong></div><a href={palette.image} target="_blank" rel="noopener noreferrer" aria-label={`Open full-size ${palette.name} map`}><ArrowUpRight size={18}/></a></div><div className="palette-study-map-image"><Image src={palette.image} width={1741} height={1727} alt={`${example.field} rendered with ${palette.name}`} priority={exampleIndex===0&&paletteIndex===0}/></div><figcaption><span>PALETTE ID</span> {palette.id} <span> · ACTUAL FIGURE</span></figcaption></figure>
    </div>
    <div className="palette-showcase-foot"><span><b>What changes:</b> the color table</span><span><b>What stays fixed:</b> data, range, contours and map geometry within each three-map comparison</span><span>Ramps show representative samples; rendering uses the complete registered color table.</span></div>
  </section>;
}
