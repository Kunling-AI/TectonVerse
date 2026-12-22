import { ArrowLeft, ArrowRight, Database, Workflow } from "lucide-react";
import type { Tutorial } from "../../data/tutorials";
import { SafeLink as Link } from "../SafeLink";
import { TutorialBadge } from "./TutorialBadge";
import { TutorialCover } from "./TutorialCover";

const evidence: Record<string,string> = {
  "read-netcdf": "The NOAA OISST figure is a result from a real NetCDF grid. Its variable, coordinates, units and sea-surface level are selected before rendering.",
  "raster-map": "The NOAA sea-surface temperature figure shows a two-dimensional raster with a quantitative colorbar. Candidate palettes share the same underlying field.",
  "raster-contour-overlay": "The EarthScope 110 km velocity-perturbation map combines a colored raster and labeled contours derived from the selected grid.",
  "map-context": "The NOAA map shows coastlines and geographic coordinates above the raster, so the colors can be located without treating borders as data contours.",
  "cns-colormap": "The NOAA anomaly comparison includes project-curated C04 anchors alongside registered color tables. C04 is not an official journal palette.",
  "natural-language-taskspec": "The NOAA example illustrates the final map produced after the planner's structured request has been checked and passed to deterministic modules.",
};

export function TutorialLayout({ tutorial }: { tutorial: Tutorial }) {
  return <article className="tutorial-detail">
    <nav className="tutorial-breadcrumb" aria-label="Breadcrumb"><Link href="/tutorials">Tutorials</Link><span>/</span><span>{tutorial.title}</span></nav>
    <header className="tutorial-detail-hero"><div><div className="tutorial-tags">{tutorial.tags.map(tag=><TutorialBadge key={tag}>{tag}</TutorialBadge>)}<TutorialBadge tone="success">{tutorial.status}</TutorialBadge></div><h1>{tutorial.title}</h1><p>{tutorial.description}</p><p className="tutorial-detail-scope">Current implementation · local NetCDF map workflow</p></div><TutorialCover slug={tutorial.slug} large/></header>
    <div className="tutorial-detail-grid"><main>
      <section className="tutorial-evidence-panel"><span className="detail-kicker">REAL FIGURE EVIDENCE</span><h2>See the implemented output</h2><p>{evidence[tutorial.slug]}</p><Link href="/visual" className="tutorial-evidence-link">Explore the palette study <ArrowRight size={15}/></Link></section>
      <section><span className="detail-kicker">IN THE CURRENT APP</span><h2>Follow the workflow</h2><ol className="tutorial-actual-steps">{tutorial.steps.map((step,index)=><li key={step}><span>0{index+1}</span><p>{step}</p></li>)}</ol></section>
      <section><span className="detail-kicker">READ THE RESULT</span><h2>What to inspect</h2><ul>{tutorial.learn.map(item=><li key={item}>{item}</li>)}</ul></section>
      <section className="coming-panel"><Workflow/><div><b>Continue with a complete real-data example</b><span>The NOAA and EarthScope walkthroughs show the exact Streamlit sequence, candidate comparisons and resulting figures.</span><Link href={tutorial.category==="ai"?"/tutorials/natural-language-scientific-figure":"/tutorials/first-visualization"}>Open the full walkthrough <ArrowRight size={14}/></Link></div></section>
    </main><aside><div><Database/><b>Input data</b><span>NetCDF · NOAA or EarthScope</span></div><div><Workflow/><b>Output</b><span>Two-dimensional PyGMT map in the current prototype</span></div></aside></div>
    <div className="tutorial-back"><Link href="/tutorials"><ArrowLeft size={15}/> All tutorials</Link><Link href="/framework">Explore framework <ArrowRight size={15}/></Link></div>
  </article>;
}
