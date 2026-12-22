import { CheckCircle2, RotateCcw } from "lucide-react";

export const refinementSteps = [
  { request: "High-temperature anomalies should stand out more, but keep the low anomalies.", effect: "Reallocate color contrast; reuse the current field and anomaly result.", modules: "Range Optimizer · CPT · renderer" },
  { request: "Use a warmer palette, but keep the range.", effect: "Reorder the three already-screened candidates; preserve range, breakpoints, and color positions.", modules: "candidate order · renderer" },
  { request: "Now I want to focus on low-temperature anomalies.", effect: "Recompute candidate ranking and color mapping; reuse the current data layer and anomaly result.", modules: "palette ranking · range · CPT" },
  { request: "Make the coastline thinner and rename the title.", effect: "Change presentation only; scientific analysis parameters remain unchanged.", modules: "renderer only" },
  { request: "Use 0 as the color-scale center.", effect: "Reject for an absolute temperature field: 0 K is not a meaningful scientific reference center.", modules: "validation · no change applied" },
];

export function RefinementLoop({ compact = false }: { compact?: boolean }) {
  return <div className={compact ? "refinement-loop compact" : "refinement-loop"}>{refinementSteps.map((step, index) => <article key={step.request}><span>{index + 1}</span><div><blockquote>“{step.request}”</blockquote><p>{step.effect}</p><small><CheckCircle2 size={13}/>{step.modules}</small></div></article>)}<div className="refinement-audit"><RotateCcw size={16}/><span>Every round records what changed and what was recomputed. Scientific refinements can be undone.</span></div></div>;
}
