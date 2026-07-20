"""Cross-module data contracts for TectonVerse.

These are intentionally minimal placeholders. Field definitions will be refined
after the first demonstration task and real datasets are confirmed.
"""

from dataclasses import dataclass, field
from typing import Any


@dataclass
class TectonData:
    """Standard container for geological data and its scientific context."""

    values: Any
    coordinates: dict[str, Any] = field(default_factory=dict)
    crs: str | None = None
    units: dict[str, str] = field(default_factory=dict)
    uncertainty: Any = None
    metadata: dict[str, Any] = field(default_factory=dict)
    source: dict[str, Any] = field(default_factory=dict)
    history: list[dict[str, Any]] = field(default_factory=list)


@dataclass
class TectonResult:
    """Standard container for results, evidence, metrics, and provenance."""

    result: Any
    coordinates: dict[str, Any] = field(default_factory=dict)
    crs: str | None = None
    units: dict[str, str] = field(default_factory=dict)
    uncertainty: Any = None
    evidence: list[dict[str, Any]] = field(default_factory=list)
    method: str | None = None
    parameters: dict[str, Any] = field(default_factory=dict)
    metrics: dict[str, float] = field(default_factory=dict)
    provenance: dict[str, Any] = field(default_factory=dict)
