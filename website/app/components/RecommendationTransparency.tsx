import { ChartNoAxesCombined, Eye, Palette, ScanSearch } from "lucide-react";

const evidence = [
  { icon: Palette, title: "Palette Selector", text: "Scientific compatibility with variable type, semantics, focus, and anomaly structure." },
  { icon: Eye, title: "Quality Control", text: "Visual checks such as lightness behavior, transition smoothness, and warnings." },
  { icon: ChartNoAxesCombined, title: "Diversity adjustment", text: "Reduces redundant choices while preserving the selector and quality evidence." },
];

export function RecommendationTransparency() {
  return <div className="recommendation-transparency">
    <div className="recommendation-evidence">{evidence.map((item) => <article key={item.title}><item.icon size={18}/><h3>{item.title}</h3><p>{item.text}</p></article>)}</div>
    <div className="recommendation-output"><ScanSearch size={21}/><div><b>Color Advice</b><span>Data range · robust background range · final display range · optimizer strategy · breakpoints · color positions · interval allocation</span></div></div>
    <p className="deterministic-note"><b>Responsibility boundary:</b> AI helps interpret and explain the request. Existing deterministic modules calculate statistics, anomaly regions, scores, range values, and color mappings.</p>
  </div>;
}
