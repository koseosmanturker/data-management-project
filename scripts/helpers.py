"""Shared helper functions for the project notebooks."""
import json
from pathlib import Path

import pandas as pd


def project_root():
    """Return the project root: the first folder, going up from here, that contains data/."""
    root = Path.cwd()
    while not (root / "data").exists() and root != root.parent:
        root = root.parent
    return root


def load_clean(name="survey_clean.csv"):
    """Load a processed survey file from data/processed/ (by default the output of notebook 03)
    and restore the category order of the labelled variables (saved by notebook 03 in
    category_orders.json), which a CSV file loses."""
    proc = project_root() / "data" / "processed"
    df = pd.read_csv(proc / name, low_memory=False, keep_default_na=False,
                     na_values=[""])   # keep_default_na=False: "NA" is a valid ISO2 code / text
    info = json.loads((proc / "category_orders.json").read_text())
    for col, categories in info["orders"].items():
        if col in df.columns:
            df[col] = pd.Categorical(df[col], categories=categories, ordered=col in info["ordered"])
    return df
