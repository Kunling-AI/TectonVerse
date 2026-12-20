import { notFound } from "next/navigation";
import { PageShell } from "../../components/PageShell";
import { TutorialLayout } from "../../components/tutorials/TutorialLayout";
import { getTutorial, tutorials } from "../../data/tutorials";
import { FirstVisualizationTutorial } from "../../components/tutorials/FirstVisualizationTutorial";
import { AIWorkflowTutorial } from "../../components/tutorials/AIWorkflowTutorial";
import { ScientificRefinementTutorial } from "../../components/tutorials/ScientificRefinementTutorial";

export function generateStaticParams() { return tutorials.map(({ slug }) => ({ slug })); }

export default async function TutorialDetail({ params }: { params: Promise<{ slug: string }> }) {
  const { slug } = await params;
  const tutorial = getTutorial(slug);
  if (!tutorial) notFound();
  if (slug === "first-visualization") return <PageShell><section className="section-pad"><FirstVisualizationTutorial/></section></PageShell>;
  if (slug === "natural-language-scientific-figure") return <PageShell><section className="section-pad"><AIWorkflowTutorial/></section></PageShell>;
  if (slug === "refine-figure") return <PageShell><section className="section-pad"><ScientificRefinementTutorial/></section></PageShell>;
  return <PageShell><section className="section-pad"><TutorialLayout tutorial={tutorial}/></section></PageShell>;
}
