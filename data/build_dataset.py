"""Refresh data/frontier-survey-dataset.xlsx from the records and model outputs.

Updates the Problems, Dependencies and Program returns sheets in place, adds
span / per-year cost and scenario columns, and writes a Scenarios sheet.
Run from the repo root: python3 data/build_dataset.py
"""
import json, os
import numpy as np
import openpyxl
from openpyxl.styles import Font

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
XLSX = os.path.join(ROOT, 'data', 'frontier-survey-dataset.xlsx')
recs = {r['id']: r for r in json.load(open(os.path.join(ROOT, 'data', 'research', 'all-records.json')))}
res = json.load(open(os.path.join(ROOT, 'model', 'results.json')))
tiers = json.load(open(os.path.join(ROOT, 'model', 'tiers10.json')))
ids = res['ids']
idx = {k: i for i, k in enumerate(ids)}
TIER_M = {'1': 10., '2': 100., '3': 1000., '4': 10000.}
cost_pv = {t: a / 1000 * sum(np.exp(-0.03 * k) for k in range(1, 11)) for t, a in TIER_M.items()}

wb = openpyxl.load_workbook(XLSX)
bold = Font(bold=True)


def r3(x):
    return None if x is None else round(float(x), 3)


# ---- Problems ----
ws = wb['Problems']
hdr = [c.value for c in ws[1]]
NEW = ['Cost span years', 'Cost per year $B (central)', 'Cost per year / current spend',
       'Years at current spend', 'Cost pricing',
       'Model: chance by 2035, baseline', 'Model: chance by 2035, AI-accelerated science',
       'Model: chance by 2050, Transformative AI', 'Model: chance by 2035, Transformative AI',
       'Value relative to RH (citation model, central)', 'Value first pass central $B']
for h in NEW:
    if h not in hdr:
        hdr.append(h)
        ws.cell(1, len(hdr), h).font = bold
col = {h: i + 1 for i, h in enumerate(hdr)}

for row in range(2, ws.max_row + 1):
    pid = ws.cell(row, 1).value
    if pid not in recs:
        continue
    r = recs[pid]
    i = idx[pid]
    sp = r['annual_us_spend_musd']
    c = r['cost_to_solve_busd']
    v = r['value_if_solved']
    put = lambda h, x: ws.cell(row, col[h], x)
    put('Spend low $M/yr', r3(sp['total'][0]))
    put('Spend high $M/yr', r3(sp['total'][1]))
    if sp.get('ai_lab_compute'):
        put('AI-lab compute low $M', r3(sp['ai_lab_compute'][0]))
        put('AI-lab compute high $M', r3(sp['ai_lab_compute'][1]))
    put('Spend method', sp.get('method'))
    put('Model: chance by 2050, baseline', r3(res['baseline']['p50'][i]))
    put('Model: chance by 2050, AI-accelerated science', r3(res['agi_full']['p50'][i]))
    put('Model: chance by 2035, baseline', r3(res['baseline']['p35'][i]))
    put('Model: chance by 2035, AI-accelerated science', r3(res['agi_full']['p35'][i]))
    put('Model: chance by 2050, Transformative AI', r3(res['agi_transformative']['p50'][i]))
    put('Model: chance by 2035, Transformative AI', r3(res['agi_transformative']['p35'][i]))
    put('Cost to solve low $B (modeled)', r3(c['low']))
    put('Cost to solve central $B (modeled)', r3(c['central']))
    put('Cost to solve high $B (modeled)', r3(c['high']))
    put('Cost assumptions', c.get('assumptions'))
    put('Cost span years', c.get('span_years'))
    put('Cost per year $B (central)', r3(c.get('per_year_busd')))
    put('Cost per year / current spend', r3(c.get('per_year_vs_current_spend')))
    put('Years at current spend', r3(c.get('years_at_current_spend')))
    put('Cost pricing', c.get('pricing', 'researcher-years and equipment'))
    vb = v.get('usd_billions')
    if vb:
        put('Value low $B (modeled)', r3(vb[0]))
        put('Value central $B (modeled)', r3(vb[1]))
        put('Value high $B (modeled)', r3(vb[2]))
    put('Value is lower bound only', 'yes' if v.get('qualitative_only') else 'no')
    put('Value metric', v.get('metric'))
    put('Value basis', v.get('basis'))
    rel = v.get('relative_to_M01')
    put('Value relative to RH (citation model, central)', r3(rel[1]) if rel else None)
    fp = v.get('first_pass')
    put('Value first pass central $B', r3(fp['usd_billions'][1]) if fp else None)
    put('Best program tier', r['program_design'].get('best_tier'))

# ---- Dependencies ----
# Only the edge revised on Dec 18 (L06 -> D01, 0.3 -> 0.4); other weights stay as first published.
ws = wb['Dependencies']
for row in range(2, ws.max_row + 1):
    if ws.cell(row, 1).value == 'L06' and ws.cell(row, 3).value == 'D01':
        ws.cell(row, 5, 0.4)

# ---- Program returns (10-year budgets) ----
ws = wb['Program returns']
for row in range(2, ws.max_row + 1):
    pid, t = ws.cell(row, 1).value, str(ws.cell(row, 3).value)
    if pid not in idx or t not in tiers:
        continue
    i = idx[pid]
    ws.cell(row, 4, TIER_M[t] * 10 / 1000)
    ws.cell(row, 5, r3(tiers[t]['dp'][i]))
    ws.cell(row, 6, round(tiers[t]['dn'][i] / cost_pv[t], 2))
    ws.cell(row, 7, round(tiers[t]['do'][i] / cost_pv[t], 2))

# ---- Scenarios ----
if 'Scenarios' in wb.sheetnames:
    del wb['Scenarios']
ws = wb.create_sheet('Scenarios', 1)
ws.append(['Scenario', 'Settings', 'Expected solved by 2035 (open problems)',
           'Expected solved by 2050 (open problems)', 'PV gain vs baseline $B (to 2050, 3%)'])
for c_ in ws[1]:
    c_.font = bold
open_ids = [k for k in ids if k not in ('M01', 'M02', 'M11', 'M12', 'M13')]
oi = [idx[k] for k in open_ids]
SC = [('baseline', 'Baseline', 'Current spending and AI trends (beta 0.25)'),
      ('baseline_pess', 'Baseline, pessimistic', 'AI insight elasticity beta 0.12'),
      ('baseline_opt', 'Baseline, optimistic', 'beta 0.40'),
      ('agi_lab2x', 'Frontier-lab investment x2', 'lab 800'),
      ('agi_cust5x', 'Research customers AI spend x5', 'cust 150'),
      ('agi_full', 'AI-accelerated science', 'lab 800, cust 150, lab automation x2'),
      ('agi_transformative', 'Transformative AI',
       'AI-accelerated science + beta 0.40 + simulation replaces up to 90% of experiment-bound work (half by 2033, scaled by sqrt(tau))'),
      ('agi_insight_only', 'Transformative, insight only', 'AI-accelerated science + beta 0.40'),
      ('agi_ceilings_only', 'Transformative, ceilings only', 'AI-accelerated science + simulation share 0.9'),
      ('lab_plus10', '+$10B/yr frontier labs', 'to 2050'),
      ('cust_plus10', '+$10B/yr research customers', 'to 2050'),
      ('conv_plus10_spread', '+$10B/yr conventional, spread', 'to 2050, by current spend share')]
for key, name, setting in SC:
    s = res[key]
    n35 = sum(s['p35'][i] for i in oi)
    n50 = sum(s['p50'][i] for i in oi)
    g = s.get('pv_gain_b')
    ws.append([name, setting, round(n35, 2), round(n50, 2), round(g, 1) if g is not None else None])
ws.column_dimensions['A'].width = 34
ws.column_dimensions['B'].width = 60

# ---- About ----
ws = wb['About']
ws['A1'] = 'US frontier research survey 2026: 74 open problems and what AI changes. Version 1 (first pass), dataset as of December 21, 2026 (revision: cost spans, math repricing, citation values, Transformative AI scenario; Dec 19: scenarios renamed).'
ws['A5'] = ('Caveat: NIH RePORTER and RCDC were blocked during research, so 69 of 74 spend figures are low confidence. '
            'Spend totals double count where problems share money. Math and physics values come from the citation value graph '
            '(OpenAlex); proof-bound math costs are AI compute plus human verification over a 3-year campaign.')
ws['A6'] = ('Report: https://github.com/federicolarumbe/frontier-research-survey/blob/main/report/frontier-research-survey.md  '
            'Interactive model: https://larumbedynamics.com/frontier/')
wb.save(XLSX)
print('saved', XLSX)
