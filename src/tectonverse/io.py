"""Lightweight scientific data input."""

from __future__ import annotations

import csv
import json
from pathlib import Path

import numpy as np


def read_table(path, *, sheet_name=0):
    """Read CSV/TSV/JSON/NPY/NPZ or Excel (with optional pandas)."""

    source = Path(path)
    suffix = source.suffix.lower()
    if suffix == ".npy":
        return np.load(source, allow_pickle=False)
    if suffix == ".npz":
        return dict(np.load(source, allow_pickle=False))
    if suffix == ".json":
        return json.loads(source.read_text(encoding="utf-8"))
    if suffix in {".csv", ".tsv"}:
        delimiter = "\t" if suffix == ".tsv" else ","
        with source.open(encoding="utf-8-sig", newline="") as handle:
            return list(csv.DictReader(handle, delimiter=delimiter))
    if suffix in {".xlsx", ".xls"}:
        try:
            import pandas as pd
        except ImportError as exc:
            raise ImportError("读取 Excel 需要安装 tectonverse[excel]") from exc
        return pd.read_excel(source, sheet_name=sheet_name)
    raise ValueError(f"不支持的数据格式: {suffix}")
