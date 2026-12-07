import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

import numpy as np
import pytest
from boeing_7e7.model import (BASE_FCF, delayed_fcf, fixed_cogs_scenario_fcf,
                             project_irr, project_npv, scenario_fcf, wacc)
from boeing_7e7.analysis import break_even_thresholds, simulated_regressions


def test_baseline_case_matches_report():
    assert len(BASE_FCF) == 34
    assert project_npv() == pytest.approx(3481.0677146, abs=1e-4)
    assert project_irr() * 100 == pytest.approx(15.66412853, abs=1e-5)


def test_wacc_and_unmodified_scenario():
    assert wacc() == pytest.approx(0.1041, abs=1e-4)
    np.testing.assert_allclose(scenario_fcf(), BASE_FCF, atol=1e-7)


def test_thresholds_are_break_even():
    thresholds = break_even_thresholds()
    for key, kwargs in (
        ("total_deliveries", lambda x: {"units": x}),
        ("cogs_percent", lambda x: {"cogs": x}),
        ("development_usd_bn", lambda x: {"development": x}),
    ):
        assert abs(project_npv(scenario_fcf(**kwargs(thresholds[key])))) < 0.001


def test_price_risk_is_stronger_with_fixed_cogs():
    assert project_npv(scenario_fcf(premium=-10)) > 0
    assert project_npv(fixed_cogs_scenario_fcf(-10)) < 0


def test_delay_reduces_npv():
    base = project_npv()
    assert base > project_npv(delayed_fcf(0.5)) > project_npv(delayed_fcf(1.0))
    assert project_npv(delayed_fcf(0.0)) == pytest.approx(base)
    with pytest.raises(ValueError):
        delayed_fcf(1.2)


def test_simulation_is_reproducible():
    scenarios1, models1, weights1 = simulated_regressions(n=50, seed=42)
    scenarios2, models2, weights2 = simulated_regressions(n=50, seed=42)
    assert scenarios1.equals(scenarios2)
    assert weights1.equals(weights2)
    assert models1["irr_percent"].rsquared > 0.8
