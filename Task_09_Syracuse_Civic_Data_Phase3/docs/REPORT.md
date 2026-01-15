# Syracuse Civic Data Report: Code Violations Trends (Analytical Report with Visuals)

## One-line purpose
Transform Syracuse Open Data on **code violations** into an evidence-based report with clear visuals and responsible recommendations.

## Stakeholder & decision context
**Stakeholder:** City operations and community organizations.  
**Decision:** Identify high-volume violation categories and time trends to guide low-risk prevention and communication efforts.  
**Risk level:** **Low-to-medium** (descriptive; not for punitive individual actions).

---

## Executive summary (≤ 300 words)
(Write after generating tables + visuals.)  
- Trend summary: …  
- Top categories: …  
- Areas with higher counts (neutral framing): …  
- **Recommendation (low risk):** …  
- Confidence: … (include uncertainty + limitations)

---

## Data provenance & scope
- Source: Syracuse Open Data portal (dataset: **Code Violations**).
- Raw dataset is not included. See `data/README.md`.
- Scope: descriptive counts and trends; no PII.

---

## Methods (brief)
1. Clean and standardize columns; parse dates.
2. Aggregate monthly counts and top categories.
3. Generate visuals from aggregated tables.
4. Produce uncertainty and sanity-check artifacts (missingness, outliers, bootstrap CI).
5. (Optional) Use LLM prompt templates to write a narrative summary; validate claims against tables.

---

## Findings (with visuals)
Insert these generated images from `outputs/figures/`:
- `violations_by_month.png`
- `top_violation_types.png`
- `top_neighborhoods.png` (if neighborhood column exists)

---

## Uncertainty & validation
Include:
- Missingness report: `outputs/tables/missingness_report.csv`
- Outlier flags + bootstrap CI: `outputs/llm_outputs/validation_summary.json`

Write 2–4 sentences describing which conclusions are stable vs uncertain.

---

## Recommendations (tiered)
### Tier 1: Operational (low risk)
- …

### Tier 2: Investigatory (medium risk)
- …

### Tier 3: High-stakes (high risk)
- …

---

## Ethical / legal considerations
- Reporting bias and uneven complaint behavior
- Avoid stigmatizing neighborhoods
- Privacy protection (no PII, no addresses)
- Appropriate use disclaimers

---

## Next steps
- Rate normalization (per housing units/population)
- Sensitivity checks (remove top months; re-rank)
- Compare across years
