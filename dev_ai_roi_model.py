from __future__ import annotations

from dataclasses import dataclass
from typing import Any
import json


@dataclass
class ROIScenario:
    label: str
    headcount: int
    adoption_pct: float
    hrs_saved_pw: float
    cost_per_hr_gbp: float
    tool_cost_pa_gbp: float
    working_weeks: int = 50
    notes: str = ""


def currency(amount: float) -> str:
    return f"GBP {amount:,.0f}"


def millions(amount: float) -> str:
    return f"GBP {amount / 1_000_000:,.1f}m"


def safe_divide(numerator: float, denominator: float) -> float | None:
    if denominator == 0:
        return None
    return numerator / denominator


def calculate_roi(scenario: ROIScenario) -> dict[str, Any]:
    active_devs = round(scenario.headcount * scenario.adoption_pct)
    hrs_saved_per_week = active_devs * scenario.hrs_saved_pw
    hrs_saved_per_year = hrs_saved_per_week * scenario.working_weeks
    capacity_value_pa = hrs_saved_per_year * scenario.cost_per_hr_gbp
    net_benefit_pa = capacity_value_pa - scenario.tool_cost_pa_gbp
    roi_multiple = safe_divide(capacity_value_pa, scenario.tool_cost_pa_gbp)
    roi_pct = safe_divide(net_benefit_pa, scenario.tool_cost_pa_gbp)
    payback_days = safe_divide(scenario.tool_cost_pa_gbp, capacity_value_pa)
    cost_per_active_dev_pa = safe_divide(scenario.tool_cost_pa_gbp, active_devs)

    return {
        "scenario": scenario.label,
        "assumptions": {
            "headcount": scenario.headcount,
            "adoption_pct": scenario.adoption_pct,
            "hrs_saved_pw": scenario.hrs_saved_pw,
            "cost_per_hr_gbp": scenario.cost_per_hr_gbp,
            "tool_cost_pa_gbp": scenario.tool_cost_pa_gbp,
            "working_weeks": scenario.working_weeks,
            "notes": scenario.notes,
        },
        "metrics": {
            "active_developers": active_devs,
            "hrs_saved_per_week": round(hrs_saved_per_week),
            "hrs_saved_per_year": round(hrs_saved_per_year),
            "capacity_value_pa_gbp": round(capacity_value_pa),
            "tool_cost_pa_gbp": round(scenario.tool_cost_pa_gbp),
            "net_benefit_pa_gbp": round(net_benefit_pa),
            "roi_multiple": round(roi_multiple, 1) if roi_multiple is not None else None,
            "roi_pct": round(roi_pct * 100, 1) if roi_pct is not None else None,
            "payback_days": round(payback_days * 365) if payback_days is not None else None,
            "cost_per_active_dev_pa_gbp": round(cost_per_active_dev_pa) if cost_per_active_dev_pa is not None else None,
        },
        "formatted": {
            "adoption_rate": f"{scenario.adoption_pct:.0%}",
            "capacity_value_pa": currency(capacity_value_pa),
            "tool_cost_pa": currency(scenario.tool_cost_pa_gbp),
            "net_benefit_pa": currency(net_benefit_pa),
            "roi_multiple": f"{roi_multiple:.1f}x" if roi_multiple is not None else "N/A",
            "roi_pct": f"{roi_pct * 100:.1f}%" if roi_pct is not None else "N/A",
            "payback_days": round(payback_days * 365) if payback_days is not None else "N/A",
            "cost_per_active_dev_pa": currency(cost_per_active_dev_pa) if cost_per_active_dev_pa is not None else "N/A",
        },
    }


def sensitivity_table(base: ROIScenario) -> list[dict[str, Any]]:
    adoption_rates = [0.40, 0.60, 0.80, 1.00]
    hrs_options = [1.5, 2.0, 3.0, 3.3]
    rows: list[dict[str, Any]] = []

    for adoption in adoption_rates:
        row: dict[str, Any] = {"adoption_pct": adoption}
        for hrs in hrs_options:
            annual_value = (
                base.headcount
                * adoption
                * hrs
                * base.cost_per_hr_gbp
                * base.working_weeks
            )
            row[f"{hrs}_hrs_pw_gbp"] = round(annual_value)
        rows.append(row)
    return rows


def print_summary(result: dict[str, Any]) -> None:
    metrics = result["metrics"]
    formatted = result["formatted"]
    print(f"\n{result['scenario']}")
    print(f"  Active developers:    {metrics['active_developers']:,}")
    print(f"  Adoption rate:        {formatted['adoption_rate']}")
    print(f"  Hours saved / week:   {metrics['hrs_saved_per_week']:,}")
    print(f"  Capacity value / yr:  {formatted['capacity_value_pa']}")
    print(f"  Net benefit / yr:     {formatted['net_benefit_pa']}")
    print(f"  ROI:                  {formatted['roi_multiple']} ({formatted['roi_pct']})")
    print(f"  Payback period:       {formatted['payback_days']} days")


def print_sensitivity(rows: list[dict[str, Any]]) -> None:
    hours = [1.5, 2.0, 3.0, 3.3]
    print("\nSensitivity table: annual capacity value")
    header = f"{'Adoption':>10}" + "".join(f"{f'{hrs}h/wk':>14}" for hrs in hours)
    print(header)
    for row in rows:
        line = f"{f'{row['adoption_pct']:.0%}':>10}"
        for hrs in hours:
            line += f"{millions(row[f'{hrs}_hrs_pw_gbp']):>14}"
        print(line)


SCENARIOS = [
    ROIScenario(
        label="Citi scenario (reported headline, 2025)",
        headcount=30_000,
        adoption_pct=1.00,
        hrs_saved_pw=3.3,
        cost_per_hr_gbp=80,
        tool_cost_pa_gbp=15_000_000,
        notes="Back-solves the reported 100,000 hours/week into 3.3 hours saved per active developer.",
    ),
    ROIScenario(
        label="Conservative scenario A",
        headcount=30_000,
        adoption_pct=0.60,
        hrs_saved_pw=2.0,
        cost_per_hr_gbp=80,
        tool_cost_pa_gbp=15_000_000,
        notes="Tests partial rollout and lower productivity gain for year-one adoption.",
    ),
    ROIScenario(
        label="Conservative scenario B",
        headcount=30_000,
        adoption_pct=0.40,
        hrs_saved_pw=1.5,
        cost_per_hr_gbp=80,
        tool_cost_pa_gbp=15_000_000,
        notes="Floor case for cautious CFO discussion: slower uptake and modest time savings.",
    ),
]


def main() -> None:
    results = [calculate_roi(scenario) for scenario in SCENARIOS]
    sensitivity = sensitivity_table(SCENARIOS[0])

    print("=" * 72)
    print("Developer AI ROI model")
    print("=" * 72)
    print("Purpose: turn adoption, time saved, and labour cost assumptions into CFO-ready ROI.")

    for result in results:
        print_summary(result)

    print_sensitivity(sensitivity)

    output = {
        "scenarios": results,
        "sensitivity_table": sensitivity,
        "key_message": (
            "Adoption rate is the dominant variable: even with only 40% adoption and 1.5 hours "
            "saved per week, the model still yields GBP 72m of annual capacity value on a GBP 15m investment."
        ),
    }

    with open("roi_scenarios.json", "w", encoding="utf-8") as handle:
        json.dump(output, handle, indent=2)

    print("\nSaved scenario output to roi_scenarios.json")


if __name__ == "__main__":
    main()
