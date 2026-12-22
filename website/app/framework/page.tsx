import { DevelopmentStatus } from "../components/DevelopmentStatus";
import { FrameworkArchitecture } from "../components/FrameworkArchitecture";
import { PageIntro } from "../components/PageIntro";
import { PageShell } from "../components/PageShell";
import { FrameworkModuleDetails } from "../components/FrameworkModuleDetails";

export default function Framework(){return <PageShell><section className="page-section section-pad framework-page"><PageIntro kicker="SYSTEM DESIGN · IMPLEMENTATION ROADMAP" title="Framework" accent="Architecture" description="AI interprets and explains controlled requests; deterministic modules perform data selection, profiling, spatial anomaly analysis, palette evaluation, range optimization, CPT construction, and PyGMT rendering."/><FrameworkArchitecture/><FrameworkModuleDetails/><DevelopmentStatus/></section></PageShell>}
