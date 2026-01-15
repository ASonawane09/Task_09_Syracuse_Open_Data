import os
import pandas as pd
from .config import Config

def _pick_first(df, candidates):
    for c in candidates:
        if c in df.columns:
            return c
    return None

def build_tables(df: pd.DataFrame, cfg: Config = Config()):
    os.makedirs(cfg.tables_dir, exist_ok=True)

    date_col = "parsed_date" if "parsed_date" in df.columns else None
    type_col = _pick_first(df, ["violation_type", "type", "category", "violation", "description"])
    neigh_col = _pick_first(df, ["neighborhood", "neighbourhood", "district", "ward"])

    tables = {}

    if date_col:
        d = df.dropna(subset=[date_col]).copy()
        d["month"] = pd.to_datetime(d[date_col]).dt.to_period("M").astype(str)
        tables["counts_by_month"] = d.groupby("month").size().reset_index(name="count").sort_values("month")

    if type_col:
        t = df[type_col].fillna("Unknown").value_counts().head(15).reset_index()
        t.columns = ["violation_type", "count"]
        tables["top_violation_types"] = t

    if neigh_col:
        t = df[neigh_col].fillna("Unknown").value_counts().head(15).reset_index()
        t.columns = ["neighborhood", "count"]
        tables["top_neighborhoods"] = t

    for name, t in tables.items():
        t.to_csv(os.path.join(cfg.tables_dir, f"{name}.csv"), index=False)

    return tables

if __name__ == "__main__":
    from .data_cleaning import clean_code_violations
    df = clean_code_violations()
    build_tables(df)
    print("Saved tables to outputs/tables/")
