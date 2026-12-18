# US frontier research survey: first pass

A priced map of 74 unsolved frontier research problems as they are worked on in the United States, as of December 2026. For each problem it estimates who works on it, how much the US spends, what solving it would cost, what it would be worth, how tractable it is for AI, and how it depends on other problems. A Monte Carlo model turns those estimates into expected solve dates under different funding and AI-investment scenarios.

This is a first pass built from public sources by Claude (Anthropic) with Federico Larumbe. It has not been peer reviewed. Most spending and cost figures are modeled, with low confidence, and every record lists its sources and gaps.

## What's here

| Path | Contents |
| --- | --- |
| `report/frontier-research-survey.md` | The full report: executive summary, US landscape, 2026 AI results, cost and value ranking, AGI chapter, dependency graph, roadmap to 2050, 74 problem profiles, methods |
| `report/figures/` | The report's five charts and diagrams |
| `data/problem-list-v1.md` | The 74 problems (IDs M, P, L, D, S, E, G, C) with bottleneck, admission tests and status |
| `data/research/all-records.json` | One structured record per problem: status, US groups, spend, researchers, cost to solve, probability of solution, value, AI tractability, model parameters, dependencies, program design. This file is canonical; the per-cluster files are the original agent outputs |
| `data/research/AGI_money.json` | Frontier-lab and research-customer AI spending used for the AGI scenarios |
| `data/research-brief.md` | The brief and JSON schema the research agents followed |
| `data/frontier-survey-dataset.xlsx` | The dataset as a spreadsheet: problems, US groups, dependencies, program returns, AGI money |
| `model/` | The solve-date model (Python, NumPy) with calibration and saved results |
| `interactive/index.html` | The interactive model page (JavaScript port of the Python model; open in a browser) |

## Running the model

Requires Python 3 and NumPy.

```
cd model
python3 run.py       # baseline, beta range, tiers, AGI scenarios -> results.json
python3 tiers10.py   # 10-year program tiers and portfolios -> tiers10.json
python3 calib2.py    # refit difficulty (scale.npy, sig.npy) to the records' P(2035), P(2050)
```

The baseline reproduces about 9.5 expected solutions by 2035 and 26.1 by 2050 among the 69 open problems.

### How the model works

Each problem has a log-normal difficulty in researcher-years, fitted so the baseline matches the research records' chances of solution by 2035 and 2050. Each year, effort accumulates as human effort times an AI speed-up. The speed-up grows with frontier-lab compute (about $400B a year, 35% cheaper each year) and with adoption by research groups (about $30B a year of AI spending), and it is capped by an experiment ceiling for each problem. A problem is solved in the year accumulated effort passes its difficulty, and solving it lowers the difficulty of the problems that depend on it. 3,000 draws per scenario; value is booked as a lump sum in the solve year, discounted at 3%. See the report's methods appendix.

## Known limitations

- Spend figures double count where problems share money, and federal figures could not be pulled from NIH RePORTER or OpenAlex (blocked in the build environment).
- Cost to solve uses spans of 8 to 30 years that are not standardized, and for proof-bound problems it is priced in human researcher-years rather than AI compute plus verification. Both are slated for revision.
- The five 2026 AI-produced mathematics proofs are treated as solved but were not yet refereed.
- The model does not make other timelines depend on AI alignment being solved.
