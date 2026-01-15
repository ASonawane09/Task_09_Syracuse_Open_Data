import os
import pandas as pd
from dateutil import parser
from .config import Config

def _standardize_columns(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()
    df.columns = [c.strip().lower().replace(" ", "_") for c in df.columns]
    return df

def _parse_date_series(s: pd.Series) -> pd.Series:
    def safe_parse(x):
        if pd.isna(x):
            return pd.NaT
        try:
            return parser.parse(str(x))
        except Exception:
            return pd.NaT
    return s.apply(safe_parse)

def clean_code_violations(cfg: Config = Config()) -> pd.DataFrame:
    if not os.path.exists(cfg.raw_path):
        raise FileNotFoundError(f"Missing raw dataset at {cfg.raw_path}. See data/README.md")

    df = pd.read_csv(cfg.raw_path)
    df = _standardize_columns(df)

    # Try to find a date column
    date_candidates = [c for c in df.columns if any(k in c for k in ["date", "created", "issued", "reported", "violation_date"])]
    if date_candidates:
        date_col = date_candidates[0]
        df["parsed_date"] = _parse_date_series(df[date_col])
    else:
        df["parsed_date"] = pd.NaT

    df = df.drop_duplicates()

    # Drop columns that look like PII if they exist
    pii_like = [c for c in df.columns if any(k in c for k in ["name", "phone", "email", "owner", "contact"])]
    if pii_like:
        df = df.drop(columns=pii_like, errors="ignore")

    os.makedirs(os.path.dirname(cfg.cleaned_path), exist_ok=True)
    df.to_csv(cfg.cleaned_path, index=False)
    return df

if __name__ == "__main__":
    clean_code_violations()
    print("Saved cleaned dataset to outputs/cleaned/")
