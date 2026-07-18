"""TectonVerse public API."""

from .database import list_templates, load_design_database
from .export import export_publication
from .io import read_table
from .maps import global_distribution_map, regional_geology_map
from .palettes import (
    FORBIDDEN_CMAPS,
    OKABE_ITO,
    TOL_MUTED,
    categorical_colors,
    recommend_style,
    validate_cmap,
)
from .projection import choose_projection
from .qa import audit_figure
from .sections import mechanism_section, multi_profile_section
from .simulation import evolution_evidence_grid, simulation_grid
from .smart import smart_plot
from .specs import AuditIssue, AuditReport, FigureRecipe, VariableSpec
from .stats import geo_scatter_stats, uncertainty_plot
from .theme import apply_theme, cns_style
from .threed import conceptual_3d, volume_fusion_view

__version__ = "0.1.0"

__all__ = [
    "AuditIssue", "AuditReport", "FigureRecipe", "VariableSpec", "apply_theme", "audit_figure",
    "categorical_colors", "choose_projection", "cns_style", "conceptual_3d", "evolution_evidence_grid",
    "export_publication", "FORBIDDEN_CMAPS", "geo_scatter_stats", "global_distribution_map",
    "list_templates", "load_design_database", "mechanism_section", "multi_profile_section", "OKABE_ITO",
    "read_table", "recommend_style", "regional_geology_map", "simulation_grid", "smart_plot",
    "TOL_MUTED", "uncertainty_plot", "validate_cmap", "volume_fusion_view",
]
