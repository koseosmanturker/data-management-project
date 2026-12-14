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


# ---------------------------------------------------------------------------------------------
# Helpers for the "Look at the data -> Change -> Check" steps used in every notebook
# ---------------------------------------------------------------------------------------------

def show_rows(df, mask, columns, n=8, sort_by=None, ascending=True, random_state=0):
    """LOOK AT THE DATA: print how many rows match `mask` and show some of them.

    Rows are a random sample (fixed seed, so the output does not change), or the first n rows
    after sorting by `sort_by`. Returns the displayed rows, so a notebook cell shows them as a table."""
    rows = df.loc[mask, columns]
    print(f"{len(rows):,} rows ({len(rows) / len(df):.1%} of all rows)")
    if sort_by is not None:
        return rows.sort_values(sort_by, ascending=ascending).head(n)
    return rows.sample(min(n, len(rows)), random_state=random_state) if len(rows) else rows


def before_after(before, after, index, columns=None, n=8):
    """CHECK: show the same rows before and after a change, side by side.

    before, after: DataFrames (or Series) with the same index; index: rows to show."""
    index = list(index)[:n]
    if isinstance(before, pd.Series):
        return pd.DataFrame({"before": before.loc[index], "after": after.loc[index]})
    columns = columns or list(before.columns)
    return pd.concat({"before": before.loc[index, columns], "after": after.loc[index, columns]}, axis=1)
