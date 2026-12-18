# Problem list v1 (first pass), Dec 16, 2026

74 problems: the 27 seeds from the prompt, Twin primes and Goldbach from the P0 list, and 45 added in the domain sweep.

**Admission tests** (a problem needs at least 3): O = open 20+ years; S = clear statement of what counts as solved; B = many results or technologies blocked on it; P = large economic or human payoff; R = named in a field roadmap (National Academies decadal survey, Clay, DARPA, NIH strategic plan and similar).

**Bottleneck codes:** Proof; Theory; Compute; Data; Experiment; Instruments; Scale-up (engineering and cost); Measurement; Conceptual.

**Status** is one of: open, partial progress, claimed solution, verified solution, accepted by the field. Status for the math rows was checked on Dec 16, 2026 (sources at the bottom). All other rows are from background knowledge and get re-checked in step 2.

## 1. Mathematics and theoretical computer science (13)

| ID | Problem | Bottleneck | Tests | Status (Dec 16, 2026) |
|---|---|---|---|---|
| M01 | Riemann Hypothesis (RH) and generalized RH for Dirichlet L-functions | Proof | O S B R | Claimed solution, Lean-verified (Alpöge with Claude, Nov 20). Independent checks under way; Clay relabelled it "Active" Nov 25. OpenAI posted a separate extended-RH proof Dec 12. Not yet accepted. |
| M02 | Navier–Stokes existence and smoothness | Proof | O S B R | Claimed solution (blowup), Lean-checked (OpenAI, Sep 8). Clay: "apparently settled", review ongoing; the fidelity of the Lean statement is disputed. |
| M03 | P vs NP | Proof | O S B P R | Open. AI labs claimed a refutation of the Exponential Time Hypothesis (ETH), which does not settle P vs NP. Unverified. |
| M04 | Yang–Mills existence and mass gap | Proof | O S B R | Partial progress: OpenAI claimed part of the existence question (Oct 26), not the mass gap. |
| M05 | Hodge conjecture | Proof | O S B R | Open. Special-family claims (OpenAI, Oct); three related papers withdrawn after errors. |
| M06 | Birch and Swinnerton-Dyer (BSD) conjecture | Proof | O S B R | Partial progress. OpenAI claim for Selmer corank 0 and 1 is under review. |
| M07 | Hilbert's 16th problem, second part | Proof | O S B R | Open, even for degree 2. |
| M08 | Langlands program | Proof | O B R | Partial progress (geometric Langlands proved 2024). |
| M09 | Twin prime conjecture | Proof | O S B | Open (bounded gaps since 2013). |
| M10 | Goldbach conjecture (strong form) | Proof | O S | Open; weak form proved 2013. Passes only 2 tests, kept because the P0 list named it. |
| M11 | abc conjecture | Proof | O S B | Disputed (Mochizuki 2012); OpenAI posted a proof of a form of it Dec 12, unverified. |
| M12 | Optimal matrix multiplication (exponent ω = 2) | Proof, Compute | O S B P | Partial progress (ω ≈ 2.37). |
| M13 | Unique Games Conjecture and hardness of approximation | Proof | O S B | Partial progress (2-to-2 theorem, 2018). |

## 2. Physics and cosmology (9)

| ID | Problem | Bottleneck | Tests | Status |
|---|---|---|---|---|
| P01 | Quantum gravity (including the black hole information problem) | Theory, Experiment | O B R | Open |
| P02 | Cosmological constant problem | Theory | O B R | Open |
| P03 | Nature of dark matter | Experiment | O S B R | Open |
| P04 | Nature of dark energy | Observation | O B R | Open (2025 DESI hints that it evolves over time) |
| P05 | Quantum measurement problem | Theory, Conceptual | O B | Open |
| P06 | Predictive theory of turbulence | Theory, Compute | O B P R | Open |
| P07 | Matter–antimatter asymmetry and neutrino masses | Experiment | O S B R | Open (DUNE, the Deep Underground Neutrino Experiment, under construction) |
| P08 | Physics beyond the Standard Model (hierarchy and strong CP problems) | Experiment, Theory | O B R | Open |
| P09 | Mechanism of high-temperature (cuprate) superconductivity | Theory, Compute | O S B P | Open |

## 3. Life sciences (8)

| ID | Problem | Bottleneck | Tests | Status |
|---|---|---|---|---|
| L01 | Origin of life (abiogenesis) | Experiment | O B R | Open. Pilot problem. |
| L02 | Genotype–phenotype map and morphogenesis | Data, Experiment | O B P R | Open |
| L03 | Kinome and signaling networks | Data, Experiment | O B P R | Partial progress. Pilot problem. |
| L04 | Chemical reaction networks (CRNs) and biological network dynamics | Theory, Data | O S B | Partial progress (includes Federico's certified Hopf results, 2026) |
| L05 | Whole-cell simulation | Data, Compute | S B P R | Partial progress (minimal cell models) |
| L06 | The immune system's code (predicting immune recognition and response) | Data | O B P R | Partial progress |
| L07 | Microbiome causality | Experiment | B P R | Partial progress |
| L08 | Synthetic life from non-living parts | Experiment | S B R | Partial progress (synthetic genomes; no bottom-up cell) |

## 4. Medicine (16)

| ID | Problem | Bottleneck | Tests | Status |
|---|---|---|---|---|
| D01 | Metastatic solid tumors (curing or controlling metastasis) | Experiment, Trials | O B P R | Partial progress |
| D02 | Pancreatic cancer | Experiment, Trials | O S P R | Partial progress (KRAS inhibitors) |
| D03 | Early cancer detection (multi-cancer blood tests) | Data, Trials | S P R | Partial progress |
| D04 | Biological aging and healthy lifespan | Experiment, Trials | O B P R | Open |
| D05 | Alzheimer's disease | Experiment, Trials | O S P R | Partial progress (anti-amyloid antibodies, modest effect) |
| D06 | Parkinson's disease and ALS (amyotrophic lateral sclerosis) | Experiment, Trials | O S P R | Open |
| D07 | Autoimmunity (restoring immune tolerance: type 1 diabetes, lupus, MS) | Experiment, Trials | O B P R | Partial progress (CAR-T, chimeric antigen receptor T-cell, remissions in lupus) |
| D08 | Antimicrobial resistance (AMR) | Experiment, Economics | O P R | Open |
| D09 | Treatment-resistant depression | Experiment, Measurement | O P R | Partial progress |
| D10 | Schizophrenia mechanism and treatment | Experiment | O P R | Partial progress |
| D11 | Protein and drug design for "undruggable" targets | Compute, Data | O B P R | Partial progress (AlphaFold 2020, de novo binders) |
| D12 | HIV cure | Experiment, Trials | O S P R | Partial progress (a handful of transplant cures) |
| D13 | Universal vaccines (influenza, coronavirus) | Experiment, Trials | O S P R | Open |
| D14 | Organ regeneration and replacement | Experiment, Scale-up | O B P R | Partial progress |
| D15 | Chronic pain and non-opioid analgesia | Experiment, Trials | O P R | Partial progress (suzetrigine approved 2025) |
| D16 | Pandemic prediction and prevention | Data, Surveillance | B P R | Open |

## 5. Mind and society (7)

| ID | Problem | Bottleneck | Tests | Status |
|---|---|---|---|---|
| S01 | The neural code | Data, Instruments | O B P R | Open (fly connectome 2024) |
| S02 | Hard problem of consciousness | Conceptual | O B | Open |
| S03 | Human connection and social psychology | Measurement, Replication | O P | Open |
| S04 | Causes of economic growth and falling research productivity | Data, Theory | O B P | Open |
| S05 | The replication crisis (reliable social and biomedical science) | Measurement | B P R | Partial progress |
| S06 | Political polarization | Measurement | B P | Open |
| S07 | Education at scale (the "two-sigma" tutoring gain for everyone) | Experiment, Scale-up | O S P | Partial progress (AI tutors, mixed evidence) |

## 6. Earth, climate and space (8)

| ID | Problem | Bottleneck | Tests | Status |
|---|---|---|---|---|
| E01 | Climate sensitivity (narrowing the range, cloud feedbacks) | Compute, Observation | O S B P R | Partial progress |
| E02 | Carbon removal at gigaton scale and low cost | Scale-up, Cost | S P R | Open |
| E03 | Ice-sheet stability and sea-level rise | Observation, Compute | O B P R | Open |
| E04 | Earthquake prediction | Data, Theory | O S P | Open |
| E05 | Subseasonal-to-seasonal weather prediction | Compute, Data | S P R | Partial progress (AI weather models) |
| E06 | Ecosystem collapse and biodiversity loss prediction | Data | B P R | Open |
| E07 | Life beyond Earth | Observation, Instruments | O S B R | Open |
| E08 | Advanced propulsion and in-space manufacturing | Scale-up | O P R | Partial progress |

## 7. Energy and materials (7)

| ID | Problem | Bottleneck | Tests | Status |
|---|---|---|---|---|
| G01 | Economical fusion power | Scale-up | O S B P R | Partial progress (ignition 2022) |
| G02 | Room-temperature, ambient-pressure superconductors | Search, Experiment | O S B P | Open |
| G03 | Grid-scale energy storage | Cost, Scale-up | S P R | Partial progress |
| G04 | First-principles materials design | Compute, Data | O B P R | Partial progress |
| G05 | Artificial photosynthesis and solar fuels | Experiment | O S P R | Partial progress |
| G06 | Ambient-condition nitrogen fixation (a Haber–Bosch alternative) | Experiment | O S P R | Open |
| G07 | Fault-tolerant quantum computing | Scale-up | O S B P R | Partial progress (Quantinuum, Infleqtion 2026 logical-qubit demos) |

## 8. Computing and AI (6)

| ID | Problem | Bottleneck | Tests | Status |
|---|---|---|---|---|
| C01 | Deep learning theory and interpretability | Theory, Compute | B P R | Partial progress |
| C02 | AI alignment | Theory, Evaluation | B P R | Open |
| C03 | Verified software at scale | Compute | O S P R | Partial progress (AI-written Lean proofs, 2026) |
| C04 | Energy cost of computation (beyond-CMOS, reversible and neuromorphic computing) | Experiment, Scale-up | O B P R | Open |
| C05 | Robust general-purpose robotics | Data, Experiment | O B P R | Partial progress |
| C06 | Reliable automated science (AI that runs research end to end) | Compute, Evaluation | B P | Partial progress (2026 AI proofs) |

## Sources for the status checks

- Riemann Hypothesis: [Banks, "The Alpöge–Claude proof of the Riemann hypothesis", arXiv 2612.09198](https://arxiv.org/pdf/2612.09198); [Riemann Proof Atlas, arXiv 2612.08225](https://arxiv.org/pdf/2612.08225)
- Navier–Stokes: [Quanta Magazine, Sep 8 2026](https://www.quantamagazine.org/ai-has-solved-one-of-maths-1-million-millennium-prize-problems-20260908/); [NPR, Sep 22 2026](https://www.npr.org/2026/09/22/nx-s1-5968588/openai-navier-stokes-problem-mathematicians-learn-little)
- OpenAI Dec 12 preprints (extended RH, abc, Schanuel): [Forklog](https://forklog.com/hub/en/ai/openai-posts-12-math-preprints-a-lean-proof-passes-independent-checks/); [Crypto Briefing](https://cryptobriefing.com/openai-proposed-proof-extended-riemann-hypothesis/)
- Millennium problem tracker (P vs NP, Yang–Mills, Hodge, BSD): [Papex, updated to late Nov 2026](https://papex.org/blog/has-ai-solved-a-millennium-prize-problem). Secondary source; step 2 checks each claim against the primary paper.
- Quantum computing 2026: [Interesting Engineering](https://interestingengineering.com/ai-robotics/7-quantum-computing-breakthroughs-that-made-headlines-in-2026)
