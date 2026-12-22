import { ArrowDown, Equal, SlidersHorizontal } from "lucide-react";

const ranges = [
  { label: "Original mapping", min: "1301.77 K", max: "1834.08 K", low: "0 below", high: "0 above", className: "original" },
  { label: "Adjusted preview", min: "1368.00 K", max: "1788.00 K", low: "126 below", high: "41 above", className: "adjusted" },
];

export function RangeComparisonDiagram() {
  return <div className="range-comparison-diagram" aria-label="Conceptual comparison of original and adjusted display ranges">
    <div className="range-comparison-head"><SlidersHorizontal size={18}/><div><b>Display Min / Max</b><span>Selected figure preview → shared three-figure rebuild</span></div></div>
    <div className="range-comparison-grid">{ranges.map((range) => <article key={range.label} className={range.className}><span>{range.label}</span><div className="range-scale"><i/><i/><i/><i/><i/></div><div className="range-values"><b>{range.min}</b><Equal size={13}/><b>{range.max}</b></div><small>{range.low} · {range.high}</small></article>)}</div>
    <div className="range-comparison-note"><ArrowDown size={14}/><span>Values remain in the source data. Finite values outside the display range use the palette endpoint colors.</span></div>
  </div>;
}
