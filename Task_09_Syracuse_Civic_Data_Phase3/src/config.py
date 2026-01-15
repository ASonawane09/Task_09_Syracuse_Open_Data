from dataclasses import dataclass

@dataclass(frozen=True)
class Config:
    raw_path: str = "data/code_violations.csv"
    cleaned_path: str = "outputs/cleaned/code_violations_cleaned.csv"
    tables_dir: str = "outputs/tables"
    figures_dir: str = "outputs/figures"
    llm_dir: str = "outputs/llm_outputs"
