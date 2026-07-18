"""Public data models used by TectonVerse."""

from __future__ import annotations

from dataclasses import asdict, dataclass, field
from typing import Any, Literal

VariableKind = Literal[
    "categorical", "sequential", "signed", "time", "depth", "uncertainty", "vector"
]


@dataclass(slots=True)
class VariableSpec:
    """Scientific meaning used to select visual encodings."""

    name: str
    kind: VariableKind = "sequential"
    units: str = ""
    center: float | None = None
    vmin: float | None = None
    vmax: float | None = None
    cmap: str | None = None
    domain: str | None = None
    description: str = ""

    def as_dict(self) -> dict[str, Any]:
        return asdict(self)


@dataclass(slots=True)
class FigureRecipe:
    """Serializable record of how a figure was produced."""

    template: str
    category: str
    variables: list[VariableSpec] = field(default_factory=list)
    parameters: dict[str, Any] = field(default_factory=dict)
    warnings: list[str] = field(default_factory=list)
    database_version: str = "3.0"

    def as_dict(self) -> dict[str, Any]:
        result = asdict(self)
        result["variables"] = [item.as_dict() for item in self.variables]
        return result


@dataclass(slots=True)
class AuditIssue:
    rule_id: str
    severity: Literal["block", "high", "medium", "info"]
    message: str
    suggestion: str = ""

    def as_dict(self) -> dict[str, str]:
        return asdict(self)


@dataclass(slots=True)
class AuditReport:
    passed: bool
    score: float
    issues: list[AuditIssue]
    metrics: dict[str, Any] = field(default_factory=dict)

    def as_dict(self) -> dict[str, Any]:
        return {
            "passed": self.passed,
            "score": self.score,
            "issues": [issue.as_dict() for issue in self.issues],
            "metrics": self.metrics,
        }
