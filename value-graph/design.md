# Citation dependency value model (design, v0)

Goal: value math (M01-M13) and physics (P01-P09) problems by how their results flow, through citations, into fields with measurable economic value.

## Graph
- Nodes: the 22 problems; math subfields (MSC top level); physics subfields; downstream fields (chemistry, materials, biology/medicine, engineering, computer science).
- Edge weight a(i->k): share of field k's references that point into node i's literature (OpenAlex concept/topic citation counts; INSPIRE for physics; zbMATH for math).
- Field-to-field flows F(j->k): share of field k's outgoing references that land in field j (OpenAlex aggregates by topic, 2015-2025 window).

## Value
V_i = direct_i + sum over paths p from i to terminal field t of  delta^(hops(p)) * prod(attribution shares on p) * c * Vfield_t
- Vfield_t: US R&D spend in field t x social rate of return (literature range 20-60%/yr) -> annual value flow; PV over 2026-2050 at 3%.
- delta: per-link discount (0.3-0.7), reflecting that each hop dilutes credit and adds delay.
- c: counterfactual factor (share of downstream value that would not happen without the solution, or would be delayed), 0.05-0.3.
- Solved via matrix form: V = (I - delta*A)^-1 * b over the field graph (converges because rows sum < 1).

## Uncertainty
Monte Carlo over delta, c, social return, citation-window choices; report median and 10-90% range per problem, then compare with the first-pass values in all-records.json.

## Data needed (network)
api.openalex.org (citation counts by topic/work), api.semanticscholar.org (citing-paper fields), inspirehep.net (physics citations), api.crossref.org / opencitations.net (backup reference lists). All are blocked by the current network policy.
