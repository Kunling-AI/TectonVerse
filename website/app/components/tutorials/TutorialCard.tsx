import { ArrowRight } from "lucide-react";
import type { Tutorial } from "../../data/tutorials";
import { SafeLink as Link } from "../SafeLink";
import { TutorialBadge } from "./TutorialBadge";
import { TutorialCover } from "./TutorialCover";

export function TutorialCard({ tutorial }: { tutorial: Tutorial }) {
  return <Link href={`/tutorials/${tutorial.slug}`} className="tutorial-card" aria-label={`Open tutorial: ${tutorial.title}`}>
    <TutorialCover slug={tutorial.slug}/><div className="tutorial-card-copy">
      <div className="tutorial-tags">{tutorial.tags.map((tag, index)=><TutorialBadge key={tag} tone={index === 0 ? "success" : "default"}>{tag}</TutorialBadge>)}</div>
      <h3>{tutorial.title}</h3><p>{tutorial.description}</p>
      <div className="tutorial-card-footer"><TutorialBadge tone="success">{tutorial.status}</TutorialBadge><span>View tutorial <ArrowRight size={14}/></span></div>
    </div>
  </Link>;
}
