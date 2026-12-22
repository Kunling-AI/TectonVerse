"use client";

import {useState} from "react";
import Image from "next/image";
import {ArrowRight,BookOpen} from "lucide-react";
import {PageShell} from "../components/PageShell";
import {SafeLink as Link} from "../components/SafeLink";
import {TutorialSection} from "../components/tutorials/TutorialSection";
import {tutorialCategories,tutorials,type TutorialCategory} from "../data/tutorials";

type Filter="all"|TutorialCategory;
const featured=[
  {number:"01 / FIRST MAP",title:"NOAA absolute temperature",description:"Upload, select and render a continuous sea-surface temperature field with cmocean thermal.",image:"/images/real-data/noaa-sst-thermal.png",href:"/tutorials/first-visualization",tag:"REAL DATA · SEQUENTIAL"},
  {number:"02 / AI WORKFLOW",title:"NOAA temperature anomaly",description:"Turn an English research request into a TaskSpec and compare signed anomaly palettes.",image:"/images/real-data/noaa-japan-vik.png",href:"/tutorials/natural-language-scientific-figure",tag:"REAL DATA · DIVERGING"},
  {number:"03 / REFINEMENT",title:"EarthScope velocity perturbation",description:"Adjust the presentation of a 110 km seismic map while preserving its scientific settings.",image:"/images/real-data/earthscope-dvs-vik.png",href:"/tutorials/refine-figure",tag:"REAL DATA · REVISION"},
];

export default function Tutorials(){
  const[filter,setFilter]=useState<Filter>("all");
  const categories=filter==="all"?tutorialCategories:tutorialCategories.filter(c=>c.id===filter);
  return <PageShell>
    <section className="atlas-tutorials-hero section-pad"><span className="atlas-kicker"><BookOpen size={16}/> LEARN THE CURRENT PROTOTYPE</span><h1>Methods you can<br/><em>follow.</em></h1><p>Start with a real NOAA or EarthScope NetCDF field, compare palette candidates, then revise a selected scientific map with a visible audit trail.</p></section>
    <section className="atlas-tutorial-feature section-pad"><div><span className="atlas-kicker">FEATURED / REAL NOAA EXAMPLE</span><h2>From question to sea-surface anomaly map.</h2><p>Use NOAA&apos;s 15 June 2023 temperature anomaly field. Select <code>temperature_anomaly</code> at sea level, emphasize the warm region east of Japan, and inspect three diverging candidates on one shared scale.</p><Link href="/tutorials/natural-language-scientific-figure" className="atlas-button solid">Follow the full workflow <ArrowRight size={17}/></Link></div><Image src="/images/real-data/noaa-japan-vik.png" width={1701} height={1825} alt="NOAA sea-surface temperature anomaly east of Japan"/></section>
    <section className="atlas-tutorial-cards section-pad" aria-label="Featured real-data tutorials">{featured.map(item=><Link key={item.href} href={item.href}><div className="featured-tutorial-image"><Image src={item.image} width={1701} height={1727} alt={item.title} sizes="(max-width: 800px) 100vw, 33vw"/><span>{item.tag}</span></div><div className="featured-tutorial-copy"><span>{item.number}</span><h3>{item.title}</h3><p>{item.description}</p><strong>Open tutorial <ArrowRight size={16}/></strong></div></Link>)}</section>
    <section className="tutorials-page section-pad atlas-tutorial-catalog"><div className="subsection-heading"><span className="atlas-kicker">IMPLEMENTED WORKFLOWS</span><h2>Explore the modules</h2><p>Every tutorial below is grounded in the current local NetCDF map workflow. Covers show figures generated from real NOAA or EarthScope data.</p></div><div className="tutorial-filters" role="group" aria-label="Filter tutorials by category"><button className={filter==="all"?"active":""} onClick={()=>setFilter("all")}>All</button>{tutorialCategories.map(c=><button key={c.id} className={filter===c.id?"active":""} onClick={()=>setFilter(c.id)}>{c.short}</button>)}</div>{categories.map(c=><TutorialSection key={c.id} category={c.id} items={tutorials.filter(item=>item.category===c.id&&!["first-visualization","natural-language-scientific-figure","refine-figure"].includes(item.slug))}/>)}</section>
  </PageShell>;
}
