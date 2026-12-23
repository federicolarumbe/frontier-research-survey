# US frontier research survey 2026: 74 open problems and what AI changes

*Version 1 (first pass), December 21, 2026.*

A priced map of 74 unsolved frontier research problems as they are worked on in the United States, as of December 2026. For each problem it estimates who works on it, how much the US spends, what solving it would cost, what it would be worth, how tractable it is for AI, and how it depends on other problems. A Monte Carlo model turns those estimates into expected solve dates under different funding and AI-investment scenarios.

This is version 1, a first pass at medium depth built from public sources by Claude (Anthropic) with Federico Larumbe. It has not been peer reviewed. Most spending and cost figures are modeled, with low confidence, and every record lists its sources and gaps.

## What's here

| Path | Contents |
| --- | --- |
| `report/frontier-research-survey.md` | The full report: executive summary, US landscape, 2026 AI results, cost and value ranking, AI chapter, dependency graph, roadmap to 2050, 74 problem profiles, methods |
| `report/citation-value.md` | Companion note: citation-based value of the math and physics problems |
| `report/figures/` | The report's charts and diagrams |
| `data/problem-list-v1.md` | The 74 problems (IDs M, P, L, D, S, E, G, C) with bottleneck, admission tests and status |
| `data/research/all-records.json` | One structured record per problem: status, US groups, spend, researchers, cost to solve, probability of solution, value, AI tractability, model parameters, dependencies, program design. This file is canonical; the per-cluster files are the original agent outputs |
| `data/research/AGI_money.json` | Frontier-lab and research-customer AI spending used for the AI scenarios |
| `data/research-brief.md` | The brief and JSON schema the research agents followed |
| `data/frontier-survey-dataset.xlsx` | The dataset as a spreadsheet: problems, scenarios, US groups, dependencies, program returns, AI money (rebuilt by `data/build_dataset.py`) |
| `model/` | The solve-date model (Python, NumPy) with calibration and saved results |
| `value-graph/` | Citation-based value model for the math and physics problems (OpenAlex field reference matrix, problem literatures, calibration on 8 solved problems against 8 unsolved controls), with raw pulls in `data/` |
| `interactive/index.html` | The interactive model page (JavaScript port of the Python model; open in a browser, or use the live copy at https://larumbedynamics.com/frontier/) |

## Running the model

Requires Python 3 and NumPy.

```
cd model
python3 run.py       # baseline, beta range, tiers, AI scenarios -> results.json
python3 tiers10.py   # 10-year program tiers and portfolios -> tiers10.json
python3 calib2.py    # refit difficulty (scale.npy, sig.npy) to the records' P(2035), P(2050)
python3 port10.py    # greedy 10-year portfolios at $50B, $100B, $200B, $1T -> port10.json
python3 summary.py   # headline numbers -> summary.json
python3 curves.py    # expected solved by year per scenario -> curves.json
```

Scenarios in `run.py`: baseline (with pessimistic and optimistic returns to AI compute), frontier-lab investment ×2, research customers' AI spend ×5, AI-accelerated science (all three levers), +\$10B a year on each lever to 2050, and Transformative AI. Transformative AI is AI-accelerated science plus optimistic returns to compute (beta 0.40) plus AI simulation that replaces part of the experiment-bound work: the share is 0.9 × √τ / (1 + e^-(t-2033)/2), where τ is the problem's automatability, so about half of experiments at τ = 0.5 are simulated by 2035. It lifts each experiment ceiling by 1 / (1 - share). Its settings are design choices, not estimates.

The baseline reproduces about 9.5 expected solutions by 2035 and 26.1 by 2050 among the 69 open problems. AI-accelerated science gives 11.4 and 29.4 (present value gained to 2050 about \$5.5 trillion at 3%), and Transformative AI gives 13.9 and 39.1 (about \$21 trillion).

### How the model works

Each problem has a log-normal difficulty in researcher-years, fitted so the baseline matches the research records' chances of solution by 2035 and 2050. Each year, effort accumulates as human effort times an AI speed-up. The speed-up grows with frontier-lab compute (about \$400B a year, 35% cheaper each year) and with adoption by research groups (about \$30B a year of AI spending), and it is capped by an experiment ceiling for each problem. A problem is solved in the year accumulated effort passes its difficulty, and solving it lowers the difficulty of the problems that depend on it. 3,000 draws per scenario; value is booked as a lump sum in the solve year, discounted at 3%. See the report's methods appendix.

## Known limitations

- Spend figures double count where problems share money, and federal figures could not be pulled from NIH RePORTER or its RCDC tables (blocked in the build environment). OpenAlex was opened later and is used only for the citation value graph.
- Cost to solve is stated as spending per year over the span each estimate assumes (8 to 30 years; 10 to 20 where a record gave none), so spans still differ by problem. Proof-bound math problems are priced as AI compute plus human verification over a 3-year campaign, calibrated on one disclosed campaign (Navier–Stokes), and math spending includes an estimate of frontier-lab compute.
- Math and physics values are citation-based instrumental values; they leave out intrinsic value and transformative tails with no citation history.
- The five 2026 AI-produced mathematics proofs are treated as solved but were not yet refereed.
- The model does not make other timelines depend on AI alignment being solved.

## How to cite

Larumbe, F. (2026). *US frontier research survey 2026: 74 open problems and what AI changes* (Version 1). Larumbe Dynamics. https://github.com/federicolarumbe/frontier-research-survey

```bibtex
@techreport{larumbe2026frontier,
  author      = {Larumbe, Federico},
  title       = {US Frontier Research Survey 2026: 74 Open Problems and What AI Changes},
  institution = {Larumbe Dynamics},
  type        = {Version 1},
  year        = {2026},
  month       = dec,
  url         = {https://github.com/federicolarumbe/frontier-research-survey}
}
```

The same metadata is in [CITATION.cff](CITATION.cff), which GitHub shows as "Cite this repository".
