"use client";

import { motion } from "framer-motion";
import { ArrowRight, GitCompareArrows, MessageSquareText, Scale, ScanSearch } from "lucide-react";
import { SafeLink } from "./SafeLink";

const updates = [
  { icon: GitCompareArrows, title: "Comparable candidates", text: "Three rendered palettes share one range, breakpoint map, projection, and scientific layout." },
  { icon: ScanSearch, title: "Explainable recommendation", text: "Palette fit, visual quality, diversity, range strategy, and anomaly influence are exposed separately." },
  { icon: MessageSquareText, title: "Multi-turn refinement", text: "Controlled requests can update scientific focus, palette order, color allocation, or presentation." },
  { icon: Scale, title: "Before / after range review", text: "Original and adjusted mappings are compared with bounds and endpoint counts before a change is accepted." },
];

export function LatestProgress() {
  return <section className="section-pad latest-progress">
    <div className="section-heading split-heading"><div><span className="kicker">OCTOBER 2026 · CURRENT PROTOTYPE</span><h3>Compare, explain,<br/><em>refine, and verify.</em></h3></div><p>The Streamlit research app now keeps scientific decisions visible while researchers compare figures and make controlled revisions.</p></div>
    <div className="latest-progress-grid">{updates.map((item, index) => <motion.article key={item.title} initial={{ opacity: 0, y: 14 }} whileInView={{ opacity: 1, y: 0 }} viewport={{ once: true }} transition={{ delay: index * .06 }}><item.icon size={20}/><span>0{index + 1}</span><h4>{item.title}</h4><p>{item.text}</p></motion.article>)}</div>
    <SafeLink href="/tutorials/refine-figure" className="latest-progress-link">Follow the five-step refinement example <ArrowRight size={15}/></SafeLink>
  </section>;
}
