# Citation-based value of math and physics problems

Dec 18, 2026 · Federico Larumbe

## Summary

This note re-estimates the value of solving the 13 math problems (M01 to M13) and 9 physics problems (P01 to P09) using real citation data from OpenAlex, an open index of about 250 million scholarly works. Value flows upstream through citations: a medical or engineering result passes part of its credit to the papers it cites, those pass part to theirs, and so on, with a discount at each link. A problem collects whatever reaches its literature. How much a solution adds to that flow is calibrated on 8 problems that were actually solved (Fermat, Poincaré, bounded prime gaps and others), compared with 8 unsolved controls.

What we learned:

1. **Relative values are now tight.** Within one simulation the uncertain economy-wide factors move every problem together, so each problem’s value relative to the Riemann Hypothesis (RH) varies only 1.1 to 2.3 times between the 10th and 90th percentiles. The first pass had no basis for ranking at all.
2. **Absolute values are still uncertain, but by about 35 to 45 times rather than 40 to 1,000 times.** Most of the remaining spread comes from one factor: how much a solution boosts its literature’s use. The natural experiments put that at about 1.1 times the existing flow (10th to 90th percentile 0.12 to 2.8).
3. **The first pass overvalued most of these problems, by about 4.5 times in total.** The sum of median values falls from \$304B to \$67B. The biggest cuts are P vs NP (from \$50B to \$0.36B, because its literature is small and cited almost only by computer science), quantum gravity and beyond-Standard-Model physics (from \$30B to about \$4 to 5B each). Matrix multiplication (M12), hardness of approximation (M13) and Hilbert’s 16th problem (M07) go up.
4. **Value reaches math mostly through two or more links.** For the Riemann Hypothesis only 20% of the value arrives by direct citation; 36% comes through one intermediate field (mostly math to computer science) and 44% through three or more links. Computer science and engineering are where most of the value of pure math originates, because they hold most US research and development (R&D) spending, even though they cite pure math rarely.
5. **Physics value comes mostly from inside physics.** About 70% of the value reaching dark matter, dark energy, quantum gravity and neutrino physics originates in physics research itself; engineering adds about 14%. The physics to chemistry to biology chain the model allows for is real but small for these problems: chemistry, materials, biology and medicine together contribute under 10% for most of them. The exceptions are cuprate superconductivity (materials 16%, engineering 24%) and turbulence (engineering 75%).
6. **The headline survey results barely move.** Rerunning the main model with the new medians changes the present value (PV) gain of the AGI-accelerated scenario (AGI is artificial general intelligence) from \$5.546T to \$5.540T, and of the conventional +\$10B a year scenario from \$1.477T to \$1.462T. Math and physics were a small share of value already; now they are smaller.

## Method

**Graph.** Nodes are the 26 OpenAlex research fields plus each problem’s literature. An edge from field k to field j carries the share of field k’s references that point into field j. I measured it on a sample of 150 articles per field (2019 to 2023), looking up the field of about 2,500 cited works each, about 63,000 lookups in all. Self-citation is high everywhere (math 77% of its references stay in math, computer science 72%, physics 77%).

**Problem literature.** For each problem, a search for its terms in titles (or titles and abstracts for narrow topics), restricted to the relevant fields. The 200 most-cited works form the core. I counted every citation to them from works published 2019 to 2023, by citing field, then sampled ranks 201 to 300 and 901 to 1,000 to extrapolate the long tail of the literature. Queries were tightened after inspecting the top hits; for example the first Riemann query pulled in a wireless-communications book, and the first matrix-multiplication query pulled in GPU (graphics processing unit) papers. Queries are in queries.json.

**Value at the source.** Each field’s value is its share of US R&D spending times a social benefit of about \$5 per \$1 of R&D (Jones and Summers, NBER, the National Bureau of Economic Research, 2020: “at least \$5”). R&D by field uses the National Center for Science and Engineering Statistics (NCSES) business R&D table for 2022 (\$692B, split by industry) plus about \$195B of government, university and nonprofit R&D. The split of industries into fields is my judgment and is varied by ±30% per field.

**Propagation.** Each unit of value created in field k passes a share θ (30% to 70%) to the work it cites, in proportion to its references, discounted by a lag of 3 to 10 years per link at 3% a year. The total through field j is T = (I − θ·lag·A)⁻¹ W, where A is the reference-share matrix and W the field values; a problem receives θ·lag × (its share of each field’s references) × T. This gives a discount per link of θ × lag, about 0.4, so a contribution three links away counts about 7% as much as a direct one.

**What a solution adds (c).** The value of solving is c × the annual flow into the literature × 17.4 (25 years, 2026 to 2050, at 3%). I calibrated c on natural experiments: the field-normalized citation flow into a problem’s literature in years 3 to 10 after its solution, divided by the 5 years before, divided by the same ratio for unsolved problems at arbitrary dates.

| Solved problem | Flow after / before | Unsolved control | Flow after / before |
| --- | --- | --- | --- |
| Fermat’s Last Theorem (1995) | 3.08 | Riemann Hypothesis (2004) | 1.41 |
| Poincaré conjecture (2003) | 5.37 | Riemann Hypothesis (2013) | 1.30 |
| Bounded prime gaps (2013) | 2.74 | Goldbach (2004) | 1.47 |
| Green–Tao primes in progressions (2004) | 2.54 | Hodge conjecture (2008) | 1.42 |
| Kadison–Singer (2013) | 4.34 | Navier–Stokes regularity (2010) | 2.13 |
| Kepler conjecture (1998) | 1.58 | Langlands (2005) | 1.72 |
| Higgs boson found (2012) | 2.28 | Dark matter (2012) | 2.01 |
| Gravitational waves detected (2016) | 4.65 | Cuprate superconductivity (2008) | 0.93 |

Solved literatures grew about 2.9 times, controls about 1.45 times, so a solution roughly doubles the flow (c ≈ 1.1). The Monte Carlo draws c by resampling these pairs, which gives 10th, 50th and 90th percentiles of 0.12, 1.1 and 2.8.

**Uncertainty.** 4,000 draws over θ, lag, the benefit per dollar (log-normal around 5), c, and each field’s R&D (±30%).

## Results

Values are PV in billions of dollars (US), median with the 10th to 90th percentile. “Relative to RH” is the problem’s value divided by the Riemann Hypothesis’s in the same draw. Hops are the share of value arriving in 1, 2, and 3 or more links.

![Turbulence and dark matter lead; most pure math sits below the Riemann Hypothesis](figures/6-citation-value.png)

*Chart: Turbulence and dark matter lead; most pure math sits below the Riemann Hypothesis (value-graph/results.json · 4,000 Monte Carlo draws · each problem's value divided by the Riemann Hypothesis's value in the same draw)*

Ranges are narrow because the most uncertain factors (how much a solution boosts its literature, and the benefit per dollar of research) move every problem together. Turbulence is worth about 24 times the Riemann Hypothesis. Of the other 12 math problems, only matrix multiplication is worth more than it; the remaining 11 are worth less.

| ID | Problem | First pass | Citation model | Relative to RH | Citations a year | Hops 1 / 2 / 3+ | Where the value originates |
| --- | --- | --- | --- | --- | --- | --- | --- |
| M01 | Riemann Hypothesis | 3 (0.5–20) | 1.1 (0.12–5.1) | 1 | 3,595 | 20 / 36 / 44% | Computer science 36%, engineering 26% |
| M02 | Navier–Stokes | 2 (0.3–10) | 0.58 (0.06–2.5) | 0.50 (0.47–0.55) | 1,692 | 24 / 35 / 41% | Engineering 40%, computer science 28% |
| M03 | P vs NP | 50 (5–5,000) | 0.36 (0.04–1.3) | 0.30 (0.20–0.46) | 243 | 65 / 22 / 12% | Computer science 91% |
| M04 | Yang–Mills mass gap | 1 (0.2–10) | 0.21 (0.02–0.91) | 0.18 (0.17–0.19) | 689 | 22 / 36 / 42% | Computer science 28%, engineering 25%, physics 18% |
| M05 | Hodge conjecture | 1 (0.1–5) | 0.11 (0.01–0.49) | 0.10 | 375 | 13 / 38 / 48% | Computer science 30%, engineering 28% |
| M06 | Birch and Swinnerton-Dyer | 1 (0.1–5) | 1.0 (0.10–4.1) | 0.85 (0.77–0.96) | 2,407 | 32 / 33 / 36% | Computer science 52% (cryptography), engineering 20% |
| M07 | Hilbert’s 16th problem | 0.3 (0.05–2) | 0.46 (0.05–2.0) | 0.40 (0.38–0.43) | 1,358 | 25 / 35 / 40% | Engineering 36%, computer science 29% |
| M08 | Langlands program | 3 (0.5–20) | 0.45 (0.05–2.0) | 0.40 (0.38–0.42) | 1,579 | 15 / 38 / 47% | Computer science 28%, engineering 28% |
| M09 | Twin primes | 0.3 (0.05–2) | 0.06 (0.01–0.24) | 0.05 | 157 | 29 / 34 / 37% | Computer science 48% |
| M10 | Goldbach | 0.1 (0.01–1) | 0.08 (0.01–0.32) | 0.07 | 187 | 33 / 32 / 35% | Computer science 53% |
| M11 | abc conjecture | 1 (0.1–5) | 0.01 (0.00–0.05) | 0.01 | 33 | 27 / 34 / 39% | Computer science 46% |
| M12 | Matrix multiplication exponent ω | 1 (0.1–10) | 2.1 (0.22–7.2) | 1.7 (1.1–2.6) | 1,356 | 65 / 22 / 12% | Computer science 89% |
| M13 | Unique Games, hardness of approximation | 0.5 (0.05–3) | 1.1 (0.12–4.0) | 0.96 (0.63–1.5) | 729 | 66 / 22 / 12% | Computer science 91% |
| P01 | Quantum gravity | 30 (5–500) | 4.1 (0.44–16) | 3.4 (2.5–5.0) | 13,394 | 48 / 28 / 25% | Physics 68%, engineering 14% |
| P02 | Cosmological constant | 10 (2–200) | 0.74 (0.08–2.8) | 0.61 (0.44–0.93) | 2,414 | 50 / 27 / 23% | Physics 73%, engineering 13% |
| P03 | Dark matter | 20 (5–200) | 9.2 (1.0–35) | 7.6 (5.5–11) | 29,374 | 51 / 27 / 22% | Physics 71%, engineering 15% |
| P04 | Dark energy | 20 (5–200) | 4.1 (0.44–16) | 3.4 (2.5–5.1) | 13,204 | 50 / 27 / 23% | Physics 72%, engineering 14% |
| P05 | Quantum measurement | 5 (1–100) | 1.7 (0.19–6.6) | 1.4 (1.1–2.1) | 5,617 | 52 / 26 / 21% | Physics 56%, engineering 19%, computer science 17% |
| P06 | Turbulence | 80 (20–300) | 29 (3.1–103) | 24 (17–36) | 51,004 | 61 / 24 / 15% | Engineering 75%, physics 9% |
| P07 | Matter–antimatter, neutrino masses | 15 (5–100) | 3.1 (0.33–12) | 2.5 (1.8–3.8) | 9,869 | 51 / 27 / 23% | Physics 73%, engineering 14% |
| P08 | Beyond the Standard Model | 30 (5–500) | 4.9 (0.53–19) | 4.1 (3.0–6.0) | 15,690 | 50 / 27 / 23% | Physics 70%, engineering 15% |
| P09 | Cuprate superconductivity | 30 (5–200) | 2.6 (0.28–9.7) | 2.1 (1.6–3.0) | 8,171 | 52 / 27 / 22% | Physics 47%, engineering 24%, materials 16% |

## What this does and does not capture

- **It measures instrumental value through research.** It counts how much other research uses a problem’s literature, weighted by what that research is worth. It leaves out the value of knowing the answer for its own sake (the main reason the US spends \$130M to \$290M a year on dark matter), and value that reaches industry without passing through papers.
- **It cannot see transformative tails that have never happened.** A practical P = NP algorithm, or a mechanism for cuprates that leads straight to room-temperature superconductors, has no citation history. The main model already carries some of this through its dependency edges (for example P09 feeds G02, room-temperature superconductors), so adding it here would double count. The first-pass high tails for P vs NP (\$5,000B) and quantum gravity (\$500B) were this kind of scenario; I would keep them as named scenarios, not in the median.
- **The calibration rests on 8 solved problems**, mostly in math, and assumes the boost lasts to 2050. More events (sensitivity conjecture, Kervaire invariant, the four solved Millennium-adjacent results) would tighten c.
- **Citations are global, values are US.** Citation shares are worldwide; they are applied to US R&D, so these are US values, consistent with the rest of the survey. Global values would be about 2.5 to 3 times larger.
- **Industry-to-field mapping is judgment.** The ±30% variation covers it, and because it moves all problems in the same direction it barely affects the relative values.

## Files

Scripts and raw data are in this repository under [value-graph/](../value-graph/): fields.py (field matrix), seeds.py and tail.py (problem literatures), events.py (natural experiments and controls), valuegraph.py (the model), results.json, and data/ with every raw OpenAlex pull.
