# Boeing 7E7 — Investment Valuation & Risk Analysis

**Python · Corporate Finance · Capital Budgeting · Sensitivity Analysis**

Independent educational case-study analysis of Boeing's proposed 7E7 aircraft program from the perspective of its **2003 investment decision**. Based on a university-style case report and the author's Python scripts (November 2026).

**Author:** A. Filippov

> This is a historical classroom investment case. Figures are case-model estimates, **not** Boeing's realized performance, a current forecast, or an investment recommendation.

## Key results

| Measure | Base case |
|---|---:|
| Weighted-average cost of capital (WACC) | **10.41%** |
| Project NPV at 10.41% WACC | **USD 3.48 billion** |
| Project IRR | **15.66%** |
| Project NPV at 14.96% WACC | **USD 0.30 billion** |

The modeled NPV is positive in the base case, but sensitive to aircraft pricing, manufacturing costs, development spending, and delivery delays. The case conclusion recommends conditional approval, subject to commercial and engineering milestones.

## Analysis

- Project-specific beta, CAPM cost of equity, after-tax cost of debt and WACC.
- A 34-year cash-flow series (2004–2037); NPV, IRR and break-even thresholds.
- Price and production-cost scenarios; development-cost and delivery sensitivities.
- A simplified commercial-phase delay model.
- **500 synthetic scenarios** with fixed random seed and descriptive OLS regressions to rank model sensitivities. These are **not observed market data**.

## Reproduce the analysis

Requires Python 3.10+.

```bash
python -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python run_analysis.py --output-dir outputs
python -m pytest -q
```

The program generates CSV tables, regression summaries, JSON results and charts in `outputs/`. It requires no private data, API keys or paid services.

## Structure

```text
src/boeing_7e7/model.py        # Base cash flows, WACC, NPV, IRR, scenario model
src/boeing_7e7/analysis.py     # Stress tests, break-even points, OLS
src/boeing_7e7/__main__.py     # Reproducible outputs and figures
tests/test_model.py            # Numerical and reproducibility tests
docs/METHODOLOGY.md            # Assumptions, caveats, data provenance
report/SUMMARY.md              # Written overview of the 24-page case report
run_analysis.py
requirements.txt
```

The original 24-page Russian-language report and original scripts are preserved in the full source archive supplied by the author. This GitHub folder contains the reorganized implementation and a report summary; the full PDF can be added separately.

See [methodology and limitations](docs/METHODOLOGY.md) before relying on model outputs.

## What this project demonstrates

Building a reproducible investment decision model; analyzing the drivers of enterprise-project value; interpreting sensitivity scenarios; communicating results with quantitative evidence.

**Limitations:** simplified tax/cost assumptions; externally supplied baseline cash flows; synthetic scenario regressions; no attempt to reproduce subsequent Boeing 787 events.
