"""Access the embedded design database."""

from __future__ import annotations

import json
from importlib.resources import files


def load_design_database() -> dict:
    resource = files("tectonverse").joinpath("data/design_database.json")
    return json.loads(resource.read_text(encoding="utf-8"))


def list_templates(category: str | None = None) -> list[dict]:
    templates = load_design_database()["templates"]
    if category is None:
        return templates
    return [item for item in templates if item["category"] == category]
