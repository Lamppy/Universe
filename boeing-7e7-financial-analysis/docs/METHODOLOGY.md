# Methodology, assumptions and limitations

## Scope

Historical university-style capital-budgeting analysis of the Boeing 7E7
project in the 2003 decision context. The 24-page Russian-language report
and author's original scripts were the analytical sources for this cleaned
implementation.

## Capital budgeting

- Risk-free rate: 4.56% (30-year US Treasury yield).
- Equity market risk premium: 6.2%; project-specific commercial-aircraft beta: ~1.494.
- Market-value capital weights: 34.4% debt / 65.6% equity.
- Pretax cost of debt: 6.03%; marginal tax rate: 35%.
- WACC: ~10.41%; calculations use 10.41% rounded.
- Baseline FCF: annual 2004–2037 (USD millions), with 2004 as time 0.
- Baseline NPV: ~USD 3,481 million; IRR: ~15.66%.

## Scenario calibration

The baseline path is taken from the case work rather than re-estimated
from independently sourced financial statements. Scenario differences are
generated using a simplified proxy for volume, price, production cost
and development spending, then applied to the original cash-flow path.

The price sensitivity compares revenue-proportional manufacturing costs
against a simplified case where manufacturing costs stay fixed at baseline
USD levels. The delivery delay shifts commercial-phase cash flows forward
without modeling overruns, changes in cost of capital or nonlinear effects.

## Regressions

500 synthetic model inputs are sampled with seed 42. The corresponding
NPV and IRR observations are **mechanically computed by this model**.
OLS coefficients describe sensitivity within specified parameter ranges;
they are not empirical evidence of causality or statistical relationships
in the real aircraft market. Squared standardized coefficients are used
as a ranking heuristic, **not** a formal decomposition of R-squared.

## Limitations

Simplified taxes, capital expenditures and working capital, no option
values or separately estimated terminal value. Does not incorporate
subsequent actual Boeing 787 outcomes, technological failure probabilities,
or industry-wide feedback effects. All results are conditional on assumptions.

## Attribution and provenance

The archived original case study and Python calculations were authored by
A. Filippov. This folder contains a reorganized, reproducible implementation
with tests. The original source archive and full report can be added to the
repository separately; the written report's main conclusions are summarized
in `report/SUMMARY.md`.
