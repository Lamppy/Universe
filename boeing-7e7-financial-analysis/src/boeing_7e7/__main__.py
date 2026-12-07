"""Generate reproducible financial results and figures."""
import argparse
import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

from .analysis import (break_even_thresholds, delay_sensitivity,
                       price_sensitivity, scenario_grid, simulated_regressions)
from .model import BASE_FCF, MODEL_WACC, project_npv, project_irr, wacc


def main():
    parser = argparse.ArgumentParser(description="Boeing 7E7 financial case analysis")
    parser.add_argument("--output-dir", type=Path, default=Path("outputs"))
    args = parser.parse_args()
    out = args.output_dir
    figdir = out / "figures"
    figdir.mkdir(parents=True, exist_ok=True)

    base = {
        "wacc_percent_rounded_report": MODEL_WACC * 100,
        "wacc_percent_from_assumptions": wacc() * 100,
        "base_npv_usd_m": project_npv(BASE_FCF),
        "base_irr_percent": project_irr(BASE_FCF) * 100,
        "break_even": break_even_thresholds(),
    }
    (out / "summary.json").write_text(json.dumps(base, ensure_ascii=False,
                                                  indent=2) + "\n", encoding="utf-8")
    price = price_sensitivity()
    delay = delay_sensitivity()
    grid = scenario_grid()
    scenarios, models, importance = simulated_regressions()
    price.to_csv(out / "price_sensitivity.csv", index=False)
    delay.to_csv(out / "delay_sensitivity.csv", index=False)
    grid.to_csv(out / "irr_scenarios.csv", index=False)
    scenarios.to_csv(out / "simulated_scenarios.csv", index=False)
    importance.to_csv(out / "relative_sensitivity_ranking.csv", header=True)
    for metric, model in models.items():
        (out / f"regression_{metric}.txt").write_text(
            model.summary().as_text() + "\n", encoding="utf-8")

    rates = np.linspace(0.08, 0.17, 200)
    npvs = [project_npv(BASE_FCF, r) / 1000 for r in rates]
    fig, ax = plt.subplots(figsize=(8, 4.8))
    ax.plot(100 * rates, npvs, color="#153b65", linewidth=2)
    ax.axhline(0, color="#888888", linewidth=1)
    for label, rate in (("Base", 0.1041), ("Alternative", 0.1182), ("Stress", 0.1496)):
        ax.scatter(100 * rate, project_npv(BASE_FCF, rate) / 1000, label=label, s=60)
    ax.set(xlabel="Discount rate / WACC (%)", ylabel="NPV (USD billions)",
           title="Boeing 7E7 — sensitivity to cost of capital")
    ax.grid(alpha=0.2)
    ax.legend(frameon=False)
    fig.tight_layout()
    fig.savefig(figdir / "npv_vs_wacc.png", dpi=150)
    plt.close(fig)

    fig, ax = plt.subplots(figsize=(8, 4.8))
    ax.plot(price.price_change_percent, price.npv_proportional_cogs_usd_m / 1000,
            marker="o", label="Production costs scale with revenue")
    ax.plot(price.price_change_percent, price.npv_fixed_cogs_usd_m / 1000,
            marker="o", label="Production costs remain fixed")
    ax.axhline(0, color="#888888", linewidth=1)
    ax.set(xlabel="Aircraft price change (%)", ylabel="NPV (USD billions)",
           title="Price sensitivity under alternative cost assumptions")
    ax.grid(alpha=0.2)
    ax.legend(frameon=False)
    fig.tight_layout()
    fig.savefig(figdir / "price_sensitivity.png", dpi=150)
    plt.close(fig)

    from .model import scenario_fcf
    dev_values = np.linspace(6, 13, 100)
    cogs_values = np.linspace(78, 88, 100)
    fig, ax = plt.subplots(figsize=(8, 4.8))
    ax.plot(dev_values, [project_npv(scenario_fcf(development=d))/1000 for d in dev_values],
            label="Development budget (USD bn)")
    ax.plot(cogs_values, [project_npv(scenario_fcf(cogs=c))/1000 for c in cogs_values],
            label="COGS / revenue (%)")
    ax.axhline(0, color="#888888", linewidth=1)
    ax.set(xlabel="Individual input value (different units; see legend)",
           ylabel="NPV (USD billions)", title="Illustrative one-at-a-time break-even sweeps")
    ax.grid(alpha=0.2)
    ax.legend(frameon=False)
    fig.tight_layout()
    fig.savefig(figdir / "cost_break_even.png", dpi=150)
    plt.close(fig)

    print("Boeing 7E7 case model — 2003 decision context")
    print(f"Base WACC (rounded): {MODEL_WACC:.2%}")
    print(f"Base NPV: USD {base['base_npv_usd_m']:,.1f} million")
    print(f"Base IRR: {base['base_irr_percent']:.2f}%")
    print(f"Outputs written to {out.resolve()}")


if __name__ == "__main__":
    main()
