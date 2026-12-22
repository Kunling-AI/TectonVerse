export function TutorialBadge({ children, tone = "default" }: { children: React.ReactNode; tone?: "default" | "success" | "planned" }) {
  return <span className={`tutorial-badge ${tone}`}>{children}</span>;
}
