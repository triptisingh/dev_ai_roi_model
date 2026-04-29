from __future__ import annotations

DEFAULT_WORKING_WEEKS: int = 50

SENSITIVITY_ADOPTION_RATES: list[float] = [0.40, 0.60, 0.80, 1.00]
SENSITIVITY_HRS_OPTIONS: list[float] = [1.5, 2.0, 3.0, 3.3]

OUTPUT_FILE: str = "roi_scenarios.json"

KEY_MESSAGE: str = (
    "Adoption rate is the dominant variable: even with only 40% adoption and 1.5 hours "
    "saved per week, the model still yields GBP 72m of annual capacity value on a GBP 15m investment."
)
