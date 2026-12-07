# HSBC Dividend Policy — Case Study

Analysis of HSBC's dividend policy, its 2020 dividend cancellation, and implications for equity valuation and capital adequacy.

## Main findings

- HSBC maintained relatively stable dividends despite substantial earnings fluctuations in 2009–2019.
- Market-model beta against the Hang Seng Index: approximately **0.755**.
- Cumulative abnormal return over 1–3 April 2020: approximately **−13.9%** (not proof of a causal effect from the dividend decision alone).
- Dividend discount valuation: about **$8.31** before the announcement and **$7.79** under a one-year postponement scenario.
- Stress scenarios examine retained capital, CET1 headroom, credit losses and risk-weighted asset growth.

## Files

- [Case report — 20 pages](report/HSBC_case_report.pdf)
- [Python notebook](case_HSBC.ipynb)
- [HSBC / Hang Seng price data](hsbc_hsi_prices.csv)

## Run

```bash
pip install -r requirements.txt
jupyter notebook case_HSBC.ipynb
```

Open the notebook and execute the cells in order. Some cells use Yahoo Finance and require network access; the case's historical price data is also included as a CSV.

**Note:** This notebook retains the original supplied calculations, but Python comments and saved cell outputs have been removed for readability. Figures and detailed explanations appear in the report. The historical analysis and scenario assumptions do not represent a current valuation or investment recommendation.
