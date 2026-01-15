# Architecture

## Pipeline
Raw (local) -> Cleaned -> Tables -> Figures -> Validation -> (Optional) LLM Narratives

- `data/code_violations.csv` (local only)
- `outputs/cleaned/` cleaned CSV
- `outputs/tables/` aggregated tables
- `outputs/figures/` charts
- `outputs/llm_outputs/` validation JSON and optional LLM transcripts

## LLM guardrails
- Prompts prohibit inventing numbers
- LLM output must be checked against saved tables
