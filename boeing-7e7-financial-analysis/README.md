# Boeing 7E7 — financial case study

A financial analysis of Boeing's proposed 7E7 aircraft program, using the assumptions available at the time of the **2003 investment decision**.

**[Read the complete report (PDF, 24 pages, in Russian)](report/Boeing_7E7_case_study_RU.pdf)**

## Results

| Metric | Estimate |
| --- | ---: |
| WACC | 10.41% |
| NPV (base case) | $3.48 billion |
| IRR | 15.66% |

The analysis covers CAPM and WACC, projected cash flows, NPV and IRR, break-even points, and sensitivity to aircraft prices, production costs and delays. The report explains the assumptions and conclusions.

## Files

- `report/` — full case-study report.
- `src/boeing_7e7/` — Python calculations and sensitivity analysis.
- `run_analysis.py` — runs the model and generates outputs.
- `tests/` — basic numerical tests.

## How to run

Requires Python 3.10+.

```bash
pip install -r requirements.txt
python run_analysis.py --output-dir outputs
python -m pytest -q
```

This is an educational case study based on historical assumptions, not Boeing's actual subsequent performance or a current investment recommendation. Some sensitivity scenarios are illustrative simulations, not observed market data.
