import type { Tutorial, TutorialCategory } from "../../data/tutorials";
import { tutorialCategories } from "../../data/tutorials";
import { TutorialBadge } from "./TutorialBadge";
import { TutorialCard } from "./TutorialCard";

export function TutorialSection({ category, items }: { category: TutorialCategory; items: Tutorial[] }) {
  const meta = tutorialCategories.find((item) => item.id === category)!;
  return <section className="tutorial-section" id={category}><div className="tutorial-section-heading"><div><span>LEARNING SERIES</span><h2>{meta.label}</h2><p>{meta.description}</p></div>{category === "ai" && <TutorialBadge tone="success">PROTOTYPE AVAILABLE</TutorialBadge>}</div><div className="tutorial-grid">{items.map((tutorial)=><TutorialCard key={tutorial.slug} tutorial={tutorial}/>)}</div></section>;
}
