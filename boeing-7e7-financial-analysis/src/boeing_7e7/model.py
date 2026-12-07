"""Valuation and case-calibrated scenario cash-flow model.

Educational reproduction of an investment case set in 2003.
Not a Boeing financial forecast or an independently estimated cash-flow model.
"""
import numpy as np
import numpy_financial as npf

YEARS = np.arange(2004, 2038)
FIRST_SALES_YEAR = 2008
MODEL_WACC = 0.1041

# USD millions; baseline cash flows from author's case-study model.
BASE_FCF = np.array([
    -292.38, -874.70, -2914.22, -844.03, -556.13, -11.09,
    1029.48, 643.60, 882.50, 912.51, 1140.48, 1533.31,
    1339.41, 2143.88, 2261.44, 2660.94, 2043.63, 1897.65,
    1398.13, 1515.90, 1590.73, 1847.86, 2081.74, 1689.12,
    1645.13, 1676.45, 1710.13, 1744.41, 1779.37, 1814.96,
    1851.14, 1888.10, 1925.52, 1963.65,
], dtype=float)

BASE_UNITS = 2500
BASE_COGS = 80.0
BASE_DEVELOPMENT = 8.0
BASE_PRICE = 136.95
INFLATION = 0.02
TAX_RATE = 0.35
SGA_SHARE = 0.08
RD_SHARE = 0.023
CAPEX_SHARE = 0.0016
NWC_SHARE = 0.067
DEV_RD_SHARE = 0.75
DEV_CAPEX_SHARE = 0.25
DEVELOPMENT_SCHEDULE = {2004: 0.05, 2005: 0.15, 2006: 0.50,
                        2007: 0.15, 2008: 0.10, 2009: 0.05}

_ACTIVE_YEARS = YEARS[YEARS >= FIRST_SALES_YEAR]
_RAW_WEIGHTS = np.array([min(i + 1, 8) for i in range(len(_ACTIVE_YEARS))], dtype=float)
_DELIVERY_WEIGHTS = _RAW_WEIGHTS / _RAW_WEIGHTS.sum()
BASE_DELIVERIES = np.zeros(len(YEARS), dtype=float)
BASE_DELIVERIES[YEARS >= FIRST_SALES_YEAR] = BASE_UNITS * _DELIVERY_WEIGHTS


def wacc(*, debt_weight=0.344, equity_weight=0.656, cost_of_debt=0.0603,
         tax_rate=TAX_RATE, risk_free_rate=0.0456, beta=1.494,
         market_risk_premium=0.062):
    """CAPM-based WACC; all rates are decimal fractions."""
    cost_of_equity = risk_free_rate + beta * market_risk_premium
    return debt_weight * cost_of_debt * (1 - tax_rate) + equity_weight * cost_of_equity


def project_npv(cash_flows=BASE_FCF, discount_rate=MODEL_WACC):
    """NPV in USD millions, with 2004 as period 0."""
    return float(npf.npv(discount_rate, np.asarray(cash_flows, dtype=float)))


def project_irr(cash_flows=BASE_FCF):
    """Annual IRR as a decimal fraction."""
    return float(npf.irr(np.asarray(cash_flows, dtype=float)))


def _raw_proxy_cash_flows(units: float, cogs: float, development: float, premium: float):
    """Simplified driver model; only its difference from baseline is used."""
    deliveries = BASE_DELIVERIES * (units / BASE_UNITS)
    prices = BASE_PRICE * (1 + premium / 100) * (1 + INFLATION) ** np.maximum(
        YEARS - FIRST_SALES_YEAR, 0)
    revenue = deliveries * prices
    production = revenue * (cogs / 100)
    sga = revenue * SGA_SHARE
    regular_rd = revenue * RD_SHARE
    regular_capex = revenue * CAPEX_SHARE
    development_spend = np.array([
        development * 1000 * DEVELOPMENT_SCHEDULE.get(int(year), 0)
        for year in YEARS])
    development_rd = development_spend * DEV_RD_SHARE
    development_capex = development_spend * DEV_CAPEX_SHARE
    # Depreciation is omitted, consistently with the original proxy script.
    ebit = revenue - production - sga - regular_rd - development_rd
    tax = np.maximum(ebit, 0) * TAX_RATE
    working_capital = revenue * NWC_SHARE
    delta_working_capital = np.diff(working_capital, prepend=0)
    return ebit - tax - development_capex - delta_working_capital - regular_capex


def scenario_fcf(units=BASE_UNITS, cogs=BASE_COGS,
                 development=BASE_DEVELOPMENT, premium=0.0):
    """Cash flows in USD millions; base FCF plus changes in a calibrated proxy."""
    baseline = _raw_proxy_cash_flows(BASE_UNITS, BASE_COGS, BASE_DEVELOPMENT, 0.0)
    scenario = _raw_proxy_cash_flows(units, cogs, development, premium)
    return BASE_FCF + (scenario - baseline)


def fixed_cogs_scenario_fcf(premium: float):
    """Price change with original production cost held constant in USD."""
    variable_cost_fcf = scenario_fcf(premium=premium)
    base_revenue = (BASE_DELIVERIES * BASE_PRICE
                    * (1 + INFLATION) ** np.maximum(YEARS - FIRST_SALES_YEAR, 0))
    scenario_revenue = base_revenue * (1 + premium / 100)
    difference = (scenario_revenue - base_revenue) * BASE_COGS / 100
    return variable_cost_fcf + difference * (1 - TAX_RATE)


def delayed_fcf(delay_fraction: float):
    """Shift a fraction of commercial-phase cash flows one year ahead."""
    if not 0 <= delay_fraction <= 1:
        raise ValueError("delay_fraction must be between 0 and 1")
    result = np.zeros(len(BASE_FCF) + 1, dtype=float)
    for i, (year, cash_flow) in enumerate(zip(YEARS, BASE_FCF)):
        if year < FIRST_SALES_YEAR:
            result[i] += cash_flow
        else:
            result[i] += (1 - delay_fraction) * cash_flow
            result[i + 1] += delay_fraction * cash_flow
    return result
