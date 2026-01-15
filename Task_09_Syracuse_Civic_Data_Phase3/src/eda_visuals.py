import os
import matplotlib.pyplot as plt
from .config import Config

def plot_counts_by_month(table, cfg: Config = Config()):
    if table is None or table.empty:
        return
    os.makedirs(cfg.figures_dir, exist_ok=True)
    plt.figure()
    plt.plot(table["month"], table["count"])
    plt.xticks(rotation=60, ha="right")
    plt.title("Code Violations Over Time (Monthly)")
    plt.xlabel("Month")
    plt.ylabel("Count")
    plt.tight_layout()
    plt.savefig(os.path.join(cfg.figures_dir, "violations_by_month.png"), dpi=200)
    plt.close()

def plot_top(table, filename, title, xcol, ycol, cfg: Config = Config()):
    if table is None or table.empty:
        return
    os.makedirs(cfg.figures_dir, exist_ok=True)
    plt.figure()
    plt.barh(table[xcol][::-1], table[ycol][::-1])
    plt.title(title)
    plt.xlabel("Count")
    plt.tight_layout()
    plt.savefig(os.path.join(cfg.figures_dir, filename), dpi=200)
    plt.close()

if __name__ == "__main__":
    from .data_cleaning import clean_code_violations
    from .analysis_tables import build_tables

    df = clean_code_violations()
    tables = build_tables(df)

    plot_counts_by_month(tables.get("counts_by_month"))
    plot_top(tables.get("top_violation_types"), "top_violation_types.png", "Top Violation Types", "violation_type", "count")
    plot_top(tables.get("top_neighborhoods"), "top_neighborhoods.png", "Top Neighborhoods (by count)", "neighborhood", "count")
    print("Saved figures to outputs/figures/")
