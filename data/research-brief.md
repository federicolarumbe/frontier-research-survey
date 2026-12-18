# Research brief for cluster agents (first pass)

You research one cluster of problems from `/mnt/project-files/survey/problem-list-v1.md` for a priced survey of US frontier research. The full survey prompt is `/mnt/project-files/Frontier problems research program survey prompt.md`; read its Workstreams A–D and Core model sections for intent. This is a FIRST PASS at medium depth: public sources, reference-class costs, difficulty by analogy. No expert elicitation, no paid databases.

## Rules
- Today is Dec 16, 2026. Use web search for anything that could have changed (budgets, status, programs). Several math problems had AI-claimed proofs in 2026; check status for every problem in your cluster.
- US only. Constant 2026 USD. If converting, say "approx. CPI-adjusted".
- Every number has a source (URL), year and confidence (high/medium/low).
- Keep MEASURED figures (budgets, grants, filings) separate from MODELED ones (cost to solve, value, probabilities). Modeled numbers are always low/central/high ranges with a one-line assumption.
- Useful public sources: NIH RePORTER (reporter.nih.gov; its API at api.reporter.nih.gov can be queried with curl), NSF Award Search, USAspending.gov, agency budget justifications, NCSES, DOE Office of Science, DARPA/ARPA-E/ARPA-H pages, SEC 10-K filings, foundation annual reports, OpenAlex API (api.openalex.org), company announcements, news.
- Budget: about 6–10 web searches/fetches per problem. Do not exhaust yourself on one number; give a range with low confidence and move on.
- File rules: /mnt/project-files is a slow network mount. Write ONLY your own output file. Use a trailing slash on directory paths, never search the whole folder, and re-read your file ~10 seconds after writing it to confirm it saved. Build the JSON in /tmp first, validate it with `python3 -I -c "import json,sys; json.load(open(sys.argv[1]))" FILE`, then copy it.

## Output
Write `/mnt/project-files/survey/research/<CLUSTER_CODE>.json`: a JSON array with one object per problem, exactly this shape (use null where unknown, never invent precision):

```json
{
  "id": "M03",
  "name": "P vs NP",
  "statement": "one line",
  "cluster": "Mathematics and theoretical computer science",
  "status": {"state": "open|partial progress|claimed solution|verified solution|accepted by the field", "detail": "1-2 sentences", "date_checked": "2026-12-16", "sources": ["url"]},
  "bottleneck": "Proof",
  "year_posed": 1971,
  "key_us_groups": [{"name": "...", "type": "university|national lab/FFRDC|nonprofit institute|corporate/AI lab|startup|federal program", "role": "one phrase"}],
  "annual_us_spend_musd": {"federal": [low, high], "corporate": [low, high], "philanthropic": [low, high], "ai_lab_compute": [low, high], "total": [low, high], "year": 2025, "kind": "measured|modeled|mixed", "confidence": "low|medium|high", "method": "one line", "sources": ["url"]},
  "us_fte_researchers": {"range": [low, high], "confidence": "low", "method": "one line"},
  "output_signal": {"papers_per_year": [low, high], "source": "OpenAlex query or estimate"},
  "cost_to_solve_busd": {"low": 0.0, "central": 0.0, "high": 0.0, "reference_class": "anchor used, e.g. Human Genome Project", "bottom_up": "people x years x cost + facilities, one line", "assumptions": "one line"},
  "p_solve": {"by2035_current": 0.0, "by2050_current": 0.0, "by2035_focused": 0.0, "by2050_focused": 0.0, "focused_means": "Tier 3, $10B over 10 years, unless stated", "basis": "one line"},
  "value_if_solved": {"usd_billions": [low, central, high] , "metric": "e.g. VSL lives, QALYs, market size x cost change, option value", "qualitative_only": false, "basis": "one line with source"},
  "ai_tractability": {"score_0_5": 0, "checkable_automatically": 0, "data_available": 0, "robotic_labs_possible": 0, "instrument_free": 0, "tau_0_1": 0.0, "note": "one line"},
  "core_model_params": {"difficulty_researcher_years": {"median": 0, "p10": 0, "p90": 0}, "experiment_ceiling_note": "what compute cannot speed up", "max_speedup_from_ai": 0.0},
  "dependencies": {"upstream": [{"id": "M02", "weight": 0.0, "mechanism": "..."}], "downstream": [{"id": "E01", "weight": 0.0, "mechanism": "..."}]},
  "program_design": {"best_tier": 1, "org_model": "prize|FRO|ARPA-style|national initiative|lab mission|AI-lab/university alliance|single company|open consortium", "anchor_groups": ["..."], "why": "one line"},
  "profile": "180-280 words of plain prose for the report: what the problem is, where it stands in Dec 2026, who works on it in the US and with what money, what a focused effort would look like, and how much AI can help. Define every acronym on first use.",
  "gaps": "what this first pass could not establish"
}
```

Notes on fields:
- difficulty_researcher_years = remaining effective full-time researcher-years (at 2026 productivity, no AI speedup) needed to solve. Calibrate by analogy: e.g. a major math conjecture that resisted ~N researchers for Y years. Wide p10–p90 is fine.
- max_speedup_from_ai = how many times faster the field could go with abundant frontier AI before hitting the experiment ceiling (Amdahl-style). Proof-bound ~10–100+; experiment-bound ~1.2–3.
- tau_0_1 = share of remaining work AI could do (proof-bound near 1).
- Dependency IDs must come from the problem list (any cluster). Weight 0–1 = how much solving the upstream cuts the downstream difficulty.
- Value: health uses DOT VSL $14.2M (2025) and QALY $100k–150k; energy uses cost change x market and EPA social cost of carbon; pure math and knowledge problems: qualitative_only true plus an option-value range and say it's a lower bound.

When done, reply with: the file path, the number of records, and 3–5 bullet findings that surprised you or that the report should headline. Keep the reply under 250 words.
