"""LLM step (manual capture)

This repo avoids hard-coding paid API calls.
Use the prompt templates in /prompts and paste in aggregated tables.

Save raw model outputs into:
- outputs/llm_outputs/llm_outputs.jsonl
"""

import os, json
from datetime import datetime
from .config import Config

def save_llm_output(prompt_name: str, model_name: str, response_text: str, cfg: Config = Config()):
    os.makedirs(cfg.llm_dir, exist_ok=True)
    path = os.path.join(cfg.llm_dir, "llm_outputs.jsonl")
    rec = {"ts": datetime.utcnow().isoformat()+"Z", "prompt": prompt_name, "model": model_name, "response": response_text}
    with open(path, "a", encoding="utf-8") as f:
        f.write(json.dumps(rec) + "\n")
    return path
