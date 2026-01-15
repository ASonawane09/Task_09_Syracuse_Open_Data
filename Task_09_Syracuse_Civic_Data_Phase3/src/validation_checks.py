import os
import json
import pandas as pd
from .config import Config

def missingness_report(df: pd.DataFrame) -> pd.DataFrame:
    rep = pd.DataFrame({
        "column": df.columns,
        "missing_pct": (df.isna().mean() * 100).round(2)
    }).sort_values("missing_pct", ascending=False)
    return rep

def outlier_months(counts_by_month: pd.DataFrame):
    if counts_by_month is None or counts_by_month.empty:
        return []
    x = counts_by_month["count"].astype(float)
    std = x.std(ddof=1)
    if std == 0 or pd.isna(std):
        return []
    z = (x - x.mean()) / std
    return counts_by_month.loc[z.abs() >= 2.5, ["month", "count"]].to_dict("records")

def bootstrap_ci_mean(counts_by_month: pd.DataFrame, n_boot: int = 2000, alpha: float = 0.05):
    if counts_by_month is None or counts_by_month.empty:
        return None
    import numpy as np
    x = counts_by_month["count"].to_numpy()
    rng = np.random.default_rng(42)
    boots = [rng.choice(x, size=len(x), replace=True).mean() for _ in range(n_boot)]
    lo = float(np.quantile(boots, alpha/2))
    hi = float(np.quantile(boots, 1-alpha/2))
    return {"metric": "mean_monthly_count", "ci_low": lo, "ci_high": hi, "n_boot": n_boot, "seed": 42}

def run_all(df: pd.DataFrame, tables: dict, cfg: Config = Config()):
    os.makedirs(cfg.tables_dir, exist_ok=True)
    os.makedirs(cfg.llm_dir, exist_ok=True)

    miss = missingness_report(df)
    miss.to_csv(os.path.join(cfg.tables_dir, "missingness_report.csv"), index=False)

    summary = {
        "outlier_months": outlier_months(tables.get("counts_by_month")),
        "bootstrap_ci": bootstrap_ci_mean(tables.get("counts_by_month")),
    }

    with open(os.path.join(cfg.llm_dir, "validation_summary.json"), "w", encoding="utf-8") as f:
        json.dump(summary, f, indent=2)

    return summary

if __name__ == "__main__":
    from .data_cleaning import clean_code_violations
    from .analysis_tables import build_tables
    df = clean_code_violations()
    tables = build_tables(df)
    run_all(df, tables)
    print("Saved validation artifacts to outputs/")
