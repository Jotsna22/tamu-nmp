"""Texas Phosphorus Index — Agronomy Tech Note 15 (Revised November 2026).

Single statewide Table 1 worksheet (no separate East/West matrices).
Weights × column factors (0 / 1 / 2 / 4 / 8) = subtotals; sum = Total Index Points.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any


def _factor(
    label: str,
    options: list[str],
    points: tuple[float, float, float, float, float],
    weight: float,
    excel: str = "",
) -> dict[str, Any]:
    return {
        "label": label,
        "options": options,
        "points": points,
        "weight": weight,
        "excel": excel,
    }


# Tech Note 15 Nov 2026 — Table 1 (Texas).
_METHODS = [
    "None Applied",
    "Placed deeper than 3 in. or broadcast and incorporated within 48 hours",
    "Surface applied 12/1-2/15",
    "Surface applied 2/16-4/15 or 6/16-11/30",
    "Surface Applied 4/16-6/15",
]

FACTORS: dict[str, dict[str, Any]] = {
    "soil_test_p": _factor(
        "Soil Test P Rating",
        ["N/A", "Very Low – Low", "Moderate", "High", "Very High"],
        (0.0, 1.0, 2.0, 4.0, 8.0),
        1.00,
    ),
    "inorganic_rate": _factor(
        "Fertilizer Phosphorus (P2O5) Application Rate",
        [
            "None Applied",
            "1-40 lbs/ac",
            "41-90 lbs/ac",
            "91-150 lbs/ac",
            ">150 lbs/ac",
        ],
        (0.0, 0.75, 1.5, 3.0, 6.0),
        0.75,
    ),
    "organic_rate": _factor(
        "Organic Phosphorus (P2O5) Application Rate",
        [
            "None Applied",
            "1-40 lbs/ac",
            "41-90 lbs/ac",
            "91-150 lbs/ac",
            ">150 lbs/ac",
        ],
        (0.0, 0.75, 1.5, 3.0, 6.0),
        0.75,
    ),
    "inorganic_method": _factor(
        "Phosphorus Fertilizer Application Method and Timing",
        list(_METHODS),
        (0.0, 0.5, 1.0, 2.0, 4.0),
        0.50,
    ),
    "organic_method": _factor(
        "Organic Phosphorus source Application Method and Timing*",
        list(_METHODS),
        (0.0, 0.5, 1.0, 2.0, 4.0),
        0.50,
    ),
    "proximity": _factor(
        "Proximity of nearest field edge to named stream or lake",
        [
            "> 2000 feet",
            "1000 – 1999 feet",
            "500 – 999 feet",
            "100 – 499 feet",
            "< 100 feet",
        ],
        (0.0, 1.25, 2.5, 5.0, 10.0),
        1.25,
    ),
    "runoff": _factor(
        "Runoff Class (Runoff Class Table 2)",
        ["Negligible", "Low", "Moderate", "High", "Very High"],
        # weight 1.50 × (0, 1, 2, 4, 8) → High = 6.0 (not a typo for 5.0)
        (0.0, 1.5, 3.0, 6.0, 12.0),
        1.50,
    ),
    "erosion": _factor(
        "Soil Erosion Ratio",
        [
            "Very Low < .25",
            "Low 0.25-.49",
            "Medium .5-.74",
            "High .75 - 1.0",
            "Very High > 1.0",
        ],
        # weight 1.00 × (0, 1, 2, 4, 8)
        (0.0, 1.0, 2.0, 4.0, 8.0),
        1.00,
    ),
}

FACTOR_ORDER = (
    "soil_test_p",
    "inorganic_rate",
    "organic_rate",
    "inorganic_method",
    "organic_method",
    "proximity",
    "runoff",
    "erosion",
)

COLUMN_FACTORS = (0, 1, 2, 4, 8)

# Tech Note 15 Nov 2026 classification (statewide).
CLASSIFICATION_ROWS = [
    {"range": "< 13.5", "potential": "Very Low - Low", "non_impaired": "500", "impaired": "300"},
    {"range": "13.5 – 23.75", "potential": "Medium", "non_impaired": "400", "impaired": "250"},
    {"range": "23.76 – 33.5", "potential": "High", "non_impaired": "300", "impaired": "200"},
    {"range": "> 33.5", "potential": "Very High", "non_impaired": "200", "impaired": "200"},
]

# Keep region-keyed alias so older callers using CLASSIFICATION_ROWS["east"] still work.
CLASSIFICATION_ROWS_BY_REGION = {
    "east": CLASSIFICATION_ROWS,
    "west": CLASSIFICATION_ROWS,
    "texas": CLASSIFICATION_ROWS,
}

EFFLUENT_NOTE = (
    "*If using effluent with less than 2% solids (applied through a center pivot), the Organic "
    "Phosphorus Source Application and Timing will be considered equivalent to “Placed deeper than "
    "3 inches or broadcast and incorporated within 48 hours”. If using effluent with 2% or more "
    "solids, not followed up with clear irrigation water or not diluted to less than 2% solids, the "
    "Organic Phosphorus Source Application and Timing will be considered as any other "
    "non-incorporated surface application."
)

# Appendix 5, Table 1 — organic amendment rate caps by P Index rating.
APPENDIX5_RATE_ROWS = [
    {
        "rating": "Very Low, Low",
        "annual": "1.0 × Annual Crop N Requirement (incl. TMDL)",
        "biennial": "Not to exceed 2 × Recommended Maximum Annual N Requirement Rate or 2 × Annual Crop P Removal Rate",
    },
    {
        "rating": "Medium",
        "annual": "1.0 × Annual Crop P Removal Rate",
        "biennial": "—",
    },
    {
        "rating": "High",
        "annual": "0.75 × Annual Crop P Removal Rate (drawdown + site assessment required)",
        "biennial": "Not Applicable",
    },
    {
        "rating": "Very High",
        "annual": "0.5 × Annual Crop P Removal Rate (drawdown + site assessment required)",
        "biennial": "Not Applicable",
    },
]

# Map runoff calculator codes (Table 2) → PI worksheet runoff options (Table 1).
RUNOFF_CODE_TO_OPTION = {
    "N": "Negligible",
    "VL": "Low",
    "L": "Low",
    "M": "Moderate",
    "H": "High",
    "VH": "Very High",
}


def factors_for_region(region: str = "texas") -> dict[str, dict[str, Any]]:
    """Return the statewide Tech Note 15 factors (region kept for call-site compatibility)."""
    return dict(FACTORS)


@dataclass(frozen=True)
class FactorScore:
    key: str
    label: str
    choice: str
    points: float


@dataclass(frozen=True)
class PhosphorusIndexResult:
    factors: tuple[FactorScore, ...]
    total: float
    classification: str
    region: str


def classify_total(total: float, region: str = "texas") -> str:
    """Statewide Tech Note 15 Nov 2026 breakpoints."""
    if total > 33.5:
        return "Very High"
    if total >= 23.76:
        return "High"
    if total >= 13.5:
        return "Medium"
    return "Very Low - Low"


def _points_for(key: str, choice: str, region: str = "texas") -> float:
    spec = factors_for_region(region)[key]
    if choice not in spec["options"]:
        raise ValueError(f"Invalid {key} selection: {choice!r}")
    idx = spec["options"].index(choice)
    return float(spec["points"][idx])


def score_phosphorus_index(selections: dict[str, str], region: str = "texas") -> PhosphorusIndexResult:
    factors_spec = factors_for_region(region)
    factors = []
    total = 0.0
    missing = [key for key in FACTOR_ORDER if not (selections.get(key) or "").strip()]
    if missing:
        raise ValueError("Place an X in the appropriate box for each Site Characteristic listed below.")
    for key in FACTOR_ORDER:
        choice = selections.get(key, "").strip()
        pts = _points_for(key, choice, region=region)
        factors.append(
            FactorScore(key=key, label=factors_spec[key]["label"], choice=choice, points=pts)
        )
        total += pts

    total = round(total, 10)
    return PhosphorusIndexResult(
        factors=tuple(factors),
        total=total,
        classification=classify_total(total, region=region),
        region="texas",
    )
