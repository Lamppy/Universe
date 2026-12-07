"""Scenario grids, break-even points, and simulated sensitivity regressions."""
import numpy as np
import numpy_financial as npf
import pandas as pd
import statsmodels.api as sm
from scipy.optimize import brentq
from .model import (BASE_FCF, delayed_fcf, fixed_cogs_scenario_fcf,
                    project_npv, scenario_fcf)


def break_even_thresholds():
    """One-variable-at-a-time NPV=0 thresholds at the base WACC."""
    return {
        "total_deliveries": float(brentq(lambda v: project_npv(scenario_fcf(units=v)), 100, 5000)),
        "cogs_percent": float(brentq(lambda v: project_npv(scenario_fcf(cogs=v)), 50, 100)),
        "development_usd_bn": float(brentq(lambda v: project_npv(scenario_fcf(development=v)), 1, 30)),
    }


def price_sensitivity(premiums=(-20, -10, -5, 0, 5, 15)):
    return pd.DataFrame([
        {
            "price_change_percent": x,
            "npv_proportional_cogs_usd_m": project_npv(scenario_fcf(premium=x)),
            "npv_fixed_cogs_usd_m": project_npv(fixed_cogs_scenario_fcf(x)),
        }
        for x in premiums
    ])


def delay_sensitivity():
    return pd.DataFrame([
        {
            "delay_years": delay,
            "npv_usd_m": project_npv(delayed_fcf(delay)),
            "npv_loss_usd_m": project_npv(BASE_FCF) - project_npv(delayed_fcf(delay)),
        }
        for delay in (0.0, 0.5, 1.0)
    ])


def scenario_grid():
    """IRR grids for project volume, price, COGS and development spending."""
    entries = []
    for units in (1500, 2000, 2500, 3000):
        for premium in (0, 5, 10, 15):
            entries.append({"grid": "sales_vs_price", "units": units,
                            "premium_percent": premium, "cogs_percent": 80,
                            "development_usd_bn": 8,
                            "irr_percent": 100 * npf.irr(scenario_fcf(units=units, premium=premium))})
    for dev in (6, 8, 10):
        for cogs in (78, 80, 82, 84):
            entries.append({"grid": "development_vs_cogs", "units": 2500,
                            "premium_percent": 0, "cogs_percent": cogs,
                            "development_usd_bn": dev,
                            "irr_percent": 100 * npf.irr(scenario_fcf(cogs=cogs, development=dev))})
    return pd.DataFrame(entries)


def simulated_regressions(n=500, seed=42):
    """OLS on simulated model outcomes, not on observed aircraft-market data."""
    rng = np.random.default_rng(seed)
    inputs = pd.DataFrame({
        "units": rng.integers(1500, 3001, n),
        "cogs_percent": rng.uniform(78, 84, n),
        "development_usd_bn": rng.uniform(6, 10, n),
        "premium_percent": rng.uniform(0, 15, n),
    })
    fcfs = [scenario_fcf(row.units, row.cogs_percent, row.development_usd_bn,
                         row.premium_percent) for row in inputs.itertuples(index=False)]
    inputs["npv_usd_m"] = [project_npv(fcf) for fcf in fcfs]
    inputs["irr_percent"] = [float(npf.irr(fcf) * 100) for fcf in fcfs]
    features = ["units", "cogs_percent", "development_usd_bn", "premium_percent"]
    scaled = (inputs[features] - inputs[features].mean()) / inputs[features].std(ddof=0)
    design = sm.add_constant(scaled)
    models = {metric: sm.OLS(inputs[metric], design).fit()
              for metric in ("npv_usd_m", "irr_percent")}
    coefficients = models["irr_percent"].params.drop("const")
    importance = (coefficients ** 2 / (coefficients ** 2).sum() * 100).rename(
        "relative_squared_coefficient_percent")
    return inputs, models, importance.sort_values(ascending=False)
