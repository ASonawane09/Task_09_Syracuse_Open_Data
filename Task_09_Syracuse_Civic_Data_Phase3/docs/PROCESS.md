# Process Log (Phase 3)

## What I completed
- Selected a Syracuse Open Data dataset suitable for civic insights: **Code Violations**
- Set up a reproducible repository that excludes raw datasets and avoids PII
- Implemented cleaning, aggregation, visualization, and validation scripts
- Added prompt templates for optional LLM narrative summaries with manual transcript capture

## How to reproduce
1. Install requirements:
   - `pip install -r requirements.txt`
2. Download dataset locally as `data/code_violations.csv` (see `data/README.md`)
3. Run pipeline:
   - `python -m src.data_cleaning`
   - `python -m src.analysis_tables`
   - `python -m src.eda_visuals`
   - `python -m src.validation_checks`
4. Fill in `docs/REPORT.md` using outputs.

## Compliance
- Raw datasets are excluded via `.gitignore`
- Cleaning drops PII-like columns if present
- Report is aggregated and neutral-framed
