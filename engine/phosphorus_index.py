"""Texas Phosphorus Index from EastTX / WestTX worksheets.

Layout matches NRCS Texas Phosphorus Index tech note Tables 1–2 and the
Excel EastTX / WestTX sheets: one X per row across columns 0 / 1 / 2 / 4 / 8.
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


# Shared rows (same wording / points on East and West sheets).
_COMMON = {
    "soil_test_p": _factor(
        "Soil Test P Level",
        ["N/A", "Very Low -Low", "Moderate", "High", "Very High"],
        (0.0, 1.0, 2.0, 4.0, 8.0),
        1.00,
        "EastTX!B8:F8",
    ),
    "inorganic_rate": _factor(
        "Phosphorus Fertilizer (P2O5) Application Rate",
        [
            "None Applied",
            "1-40 lbs/ac P2O5",
            "41-90 lbs/ac P2O5",
            "91-150 lbs/ac P2O5",
            ">150 lbs/ac P2O5",
        ],
        (0.0, 0.75, 1.5, 3.0, 6.0),
        0.75,
    ),
    "organic_rate": _factor(
        "Organic Phosphorus (P2O5) Application Rate",
        [
            "None Applied",
            "1-40 lbs/ac P2O5",
            "41-90 lbs/ac P2O5",
            "91-150 lbs/ac P2O5",
            ">150 lbs/ac P2O5",
        ],
        (0.0, 0.75, 1.5, 3.0, 6.0),
        0.75,
    ),
    "proximity": _factor(
        "Proximity of Nearest Field Application Area to Named Stream or Lake",
        [
            "Very Low      >2000 feet",
            "Low                         1000 - 1999 feet",
            "Medium                 500 - 999 feet",
            "High                        100 - 499 feet",
            "Very High             <100 feet",
        ],
        (0.0, 1.25, 2.5, 5.0, 10.0),
        1.25,
    ),
    "runoff": _factor(
        "Runoff Class (Runoff Class Table)",
        ["Negligible", "Very Low or Low", "Moderate", "High", "Very High"],
        (0.0, 1.0, 2.0, 4.0, 8.0),
        1.00,
    ),
    "erosion": _factor(
        "Soil Erosion (All Sources)",
        [
            "Very Low  <1 t/ac",
            "Low                         1-3 t/ac",
            "Medium                  3-5 t/ac",
            "High                         5-10 t/ac",
            "Very High           >10 t/ac",
        ],
        (0.0, 1.5, 3.0, 6.0, 12.0),
        1.50,
    ),
}

_EAST_METHODS = {
    "inorganic_method": _factor(
        "Phosphorus Fertilizer Application Method and Timing",
        [
            "None Applied",
            "Placed Deeper than 2 in. or broadcast with incorporation within 48 hrs.*",
            "Surface applied only between 12/1 - 2/15",
            "Surface applied only during the period 6/16 - 4/15",
            "Surface Applied 1/1 -12/31",
        ],
        (0.0, 0.5, 1.0, 2.0, 4.0),
        0.50,
    ),
    "organic_method": _factor(
        "Organic Phosphorus Source Application Method and Timing",
        [
            "None Applied",
            "Placed Deeper than 2 in. or broadcast with incorporation within 48 hrs.*",
            "Surface applied only between 12/1 - 2/15",
            "Surface applied only during the period 6/16 - 4/15",
            "Surface Applied 1/1 -12/31",
        ],
        (0.0, 0.5, 1.0, 2.0, 4.0),
        0.50,
    ),
}

_WEST_METHODS = {
    "inorganic_method": _factor(
        "Phosphorus Fertilizer Application Method and Timing",
        [
            "None Applied",
            "Placed Deeper than 2 in. or broadcast and incorporated within 48 hrs.*",
            "Incorporated immediately before Planting or Green-Up",
            "Incorporated > 4 months before planting or surface applied < 4 months before planting",
            "Surface applied > 4 months before planting",
        ],
        (0.0, 0.5, 1.0, 2.0, 4.0),
        0.50,
    ),
    "organic_method": _factor(
        "Organic Phosphorus Source Application Method and Timing",
        [
            "None Applied",
            "Placed Deeper than 2 in. or broadcast and incorporated within 48 hrs.*",
            "Incorporated immediately before Planting",
            "Incorporated > 4 months before planting or surface applied < 4 months before Planting or Green-Up",
            "Surface applied > 4 months before Planting or Green-Up",
        ],
        (0.0, 0.5, 1.0, 2.0, 4.0),
        0.50,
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

# Column factor headers shown on the worksheet (weight × these values = points).
COLUMN_FACTORS = (0, 1, 2, 4, 8)

CLASSIFICATION_ROWS = {
    "east": [
        {"range": "< 12", "potential": "Very Low - Low", "non_impaired": "500", "impaired": "300"},
        {"range": "12 – 22.75", "potential": "Medium", "non_impaired": "400", "impaired": "250"},
        {"range": "23 - 32", "potential": "High", "non_impaired": "300", "impaired": "200"},
        {"range": "> 32", "potential": "Very High", "non_impaired": "200", "impaired": "200"},
    ],
    "west": [
        {"range": "< 15", "potential": "Very Low - Low", "non_impaired": "500", "impaired": "300"},
        {"range": "15 – 24.75", "potential": "Medium", "non_impaired": "400", "impaired": "250"},
        {"range": "25 - 35", "potential": "High", "non_impaired": "300", "impaired": "200"},
        {"range": "> 35", "potential": "Very High", "non_impaired": "200", "impaired": "200"},
    ],
}

EFFLUENT_NOTE = (
    '*If using effluent with less than 2% solids (applied through a center pivot), the Organic '
    'Phosphorus Source Application and Timing, would be considered equivalent to “Placed deeper '
    'than 2 inches or broadcast and incorporated with 48 hours”. If using effluent with 2% or more '
    'solids, not followed up with clear irrigation water, or not diluted to less than 2% solids, the '
    'Organic Phosphorus Source Application and Timing, would be considered as any other '
    'non-incorporated surface application.'
)


def factors_for_region(region: str = "east") -> dict[str, dict[str, Any]]:
    methods = _EAST_METHODS if region != "west" else _WEST_METHODS
    return {**_COMMON, **methods}


# Back-compat for imports that expect FACTORS (East sheet).
FACTORS = factors_for_region("east")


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


def classify_total(total: float, region: str = "east") -> str:
    """EastTX / WestTX classification breakpoints."""
    if region == "west":
        if total >= 35.1:
            return "Very High"
        if total >= 25:
            return "High"
        if total >= 15:
            return "Medium"
        return "Very Low - Low"
    if total >= 32.1:
        return "Very High"
    if total >= 23:
        return "High"
    if total >= 12:
        return "Medium"
    return "Very Low - Low"


def _points_for(key: str, choice: str, region: str = "east") -> float:
    spec = factors_for_region(region)[key]
    if choice not in spec["options"]:
        raise ValueError(f"Invalid {key} selection: {choice!r}")
    idx = spec["options"].index(choice)
    return float(spec["points"][idx])


def score_phosphorus_index(selections: dict[str, str], region: str = "east") -> PhosphorusIndexResult:
    factors_spec = factors_for_region(region)
    factors = []
    total = 0.0
    missing = [key for key in FACTOR_ORDER if not (selections.get(key) or "").strip()]
    if missing:
        # Require a full worksheet row set, same as placing an X in every characteristic.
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
        region=region,
    )
