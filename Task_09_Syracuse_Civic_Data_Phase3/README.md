# Task 09: Syracuse Open Data Capstone (Phase 3)

## Topic
**Code Violations Trends in Syracuse** — analytical report with visuals using Syracuse Open Data.

## Data policy
Raw datasets are **not included** in this repository. Follow `data/README.md` to download the dataset locally.
The `.gitignore` prevents accidental commits of raw data.

## Run the pipeline
```bash
pip install -r requirements.txt
python -m src.data_cleaning
python -m src.analysis_tables
python -m src.eda_visuals
python -m src.validation_checks
```

## Outputs (generated locally)
- `outputs/tables/` — aggregated CSV summaries
- `outputs/figures/` — PNG charts
- `outputs/llm_outputs/` — validation summary + optional LLM transcripts

## Report
Complete the stakeholder-style analytical report in `docs/REPORT.md` after generating outputs.
