"""Automated pre-publication checks derived from the CNS checklist."""

from __future__ import annotations

from collections import Counter

from .palettes import FORBIDDEN_CMAPS
from .specs import AuditIssue, AuditReport, FigureRecipe


def audit_figure(fig, *, recipe: FigureRecipe | None = None, target_dpi: int = 300) -> AuditReport:
    issues: list[AuditIssue] = []
    fonts = []
    cmap_names = []
    panel_labels = set()
    alpha_semantics = 0

    for ax in fig.axes:
        for text in [ax.title, ax.xaxis.label, ax.yaxis.label, *ax.texts, *ax.get_xticklabels(), *ax.get_yticklabels()]:
            if text.get_text():
                fonts.append(float(text.get_fontsize()))
                if text.get_text().strip().lower() in set("abcdefghijklmnopqrstuvwxyz"):
                    panel_labels.add(text.get_text().strip().lower())
        for image in ax.images:
            if image.get_cmap() is not None:
                cmap_names.append(image.get_cmap().name)
            if image.get_alpha() not in (None, 1):
                alpha_semantics += 1
        for collection in ax.collections:
            cmap = collection.get_cmap()
            if cmap is not None:
                cmap_names.append(cmap.name)
            if collection.get_alpha() not in (None, 1):
                alpha_semantics += 1

    forbidden = sorted({name for name in cmap_names if name.lower() in FORBIDDEN_CMAPS})
    if forbidden:
        issues.append(AuditIssue("Q03", "block", f"检测到默认禁用色带: {', '.join(forbidden)}", "替换为 viridis/cividis/inferno 或中心明确的分歧色。"))
    min_font = min(fonts) if fonts else None
    if min_font is not None and min_font < 7:
        issues.append(AuditIssue("Q09", "high", f"最小字号 {min_font:g} pt，单栏缩放后可能不可读。", "将最小等效字号提高到 7 pt。"))
    if len(fig.axes) > 2 and not panel_labels:
        issues.append(AuditIssue("Q10", "high", "多面板图未检测到面板字母。", "调用 label_panels() 建立连续阅读顺序。"))
    if alpha_semantics > 8:
        issues.append(AuditIssue("Q18", "medium", "大量图元使用透明度，语义可能不唯一。", "只让透明度承担遮挡、密度或不确定性中的一种含义。"))
    if recipe:
        for warning in recipe.warnings:
            issues.append(AuditIssue("Q17", "high", warning, "补齐不确定性或在图注说明边界。"))
        for variable in recipe.variables:
            if variable.kind == "signed" and variable.center is None:
                issues.append(AuditIssue("Q02", "block", f"{variable.name} 是正负量但未显式记录中心值。", "设置 VariableSpec.center=0 或参考值。"))

    weights = {"block": 25, "high": 12, "medium": 5, "info": 1}
    score = max(0.0, 100.0 - sum(weights[item.severity] for item in issues))
    passed = not any(item.severity == "block" for item in issues)
    return AuditReport(
        passed,
        score,
        issues,
        {
            "axes": len(fig.axes),
            "minimum_font_pt": min_font,
            "colormaps": sorted(Counter(cmap_names).items()),
            "panel_labels": sorted(panel_labels),
            "target_dpi": target_dpi,
        },
    )

