"""Texas Phosphorus Index transcribed from EastTX / East_PI sheets.

Excel lets the user place a single X in columns B–F for each site
characteristic. Points come from East_PI (weight × 1/2/4/8). Classification
uses EastTX!D25:

    IF(total>=32.1, "Very High", VLOOKUP(total, I31:K35, 2))

WestTX formulas currently point at East_PI for the same point values (legacy
quirk). Cached West_PI products match East_PI, so one table is Excel-accurate.
"""

from __future__ import annotations

from dataclasses import dataclass

# Column B is N/A or the lowest bin (0 pts). C–F are Very Low-Low … Very High.
FACTORS: dict[str, dict] = {
    "soil_test_p": {
        "label": "Soil Test P Level",
        "excel": "EastTX!B9:F9 → East_PI!D6:G6",
        "options": [
            "N/A",
            "Very Low – Low",
            "Moderate",
            "High",
            "Very High",
        ],
        "points": (0.0, 1.0, 2.0, 4.0, 8.0),
    },
    "inorganic_rate": {
        "label": "Phosphorus Fertilizer (P2O5) Application Rate",
        "excel": "EastTX!B11:F11 → East_PI!D8:G8",
        "options": [
            "None Applied",
            "1–40 lbs/ac P2O5",
            "41–90 lbs/ac P2O5",
            "91–150 lbs/ac P2O5",
            ">150 lbs/ac P2O5",
        ],
        "points": (0.0, 0.75, 1.5, 3.0, 6.0),
    },
    "organic_rate": {
        "label": "Organic Phosphorus (P2O5) Application Rate",
        "excel": "EastTX!B13:F13 → East_PI!D10:G10",
        "options": [
            "None Applied",
            "1–40 lbs/ac P2O5",
            "41–90 lbs/ac P2O5",
            "91–150 lbs/ac P2O5",
            ">150 lbs/ac P2O5",
        ],
        "points": (0.0, 0.75, 1.5, 3.0, 6.0),
    },
    "inorganic_method": {
        "label": "Phosphorus Fertilizer Application Method and Timing",
        "excel": "EastTX!B15:F15 → East_PI!D14:G14",
        "options": [
            "None Applied",
            "Placed deeper than 2 in. or broadcast with incorporation within 48 hrs.",
            "Surface applied only between 12/1 – 2/15",
            "Surface applied only during 6/16 – 4/15",
            "Surface applied 1/1 – 12/31",
        ],
        "points": (0.0, 0.5, 1.0, 2.0, 4.0),
    },
    "organic_method": {
        "label": "Organic Phosphorus Source Application Method and Timing",
        "excel": "EastTX!B17:F17 → East_PI!D12:G12",
        "options": [
            "None Applied",
            "Placed deeper than 2 in. or broadcast with incorporation within 48 hrs.*",
            "Surface applied only between 12/1 – 2/15",
            "Surface applied only during 6/16 – 4/15",
            "Surface applied 1/1 – 12/31",
        ],
        "points": (0.0, 0.5, 1.0, 2.0, 4.0),
    },
    "proximity": {
        "label": "Proximity of Nearest Field Application Area to Named Stream or Lake",
        "excel": "EastTX!B19:F19 → East_PI!D16:G16",
        "options": [
            "Very Low  >2000 feet",
            "Low  1000–1999 feet",
            "Medium  500–999 feet",
            "High  100–499 feet",
            "Very High  <100 feet",
        ],
        "points": (0.0, 1.25, 2.5, 5.0, 10.0),
    },
    "runoff": {
        "label": "Runoff Class",
        "excel": "EastTX!B21:F21 → East_PI!D20:G20",
        "options": [
            "Negligible",
            "Very Low or Low",
            "Moderate",
            "High",
            "Very High",
        ],
        "points": (0.0, 1.0, 2.0, 4.0, 8.0),
    },
    "erosion": {
        "label": "Soil Erosion (All Sources)",
        "excel": "EastTX!B23:F23 → East_PI!D18:G18",
        "options": [
            "Very Low  <1 t/ac",
            "Low  1–3 t/ac",
            "Medium  3–5 t/ac",
            "High  5–10 t/ac",
            "Very High  >10 t/ac",
        ],
        "points": (0.0, 1.5, 3.0, 6.0, 12.0),
    },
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


def classify_total(total: float) -> str:
    """EastTX!D25 / VLOOKUP on I31:K35 plus the >=32.1 shortcut."""
    if total >= 32.1:
        return "Very High"
    if total >= 23:
        return "High"
    if total >= 12:
        return "Medium"
    return "Very Low - Low"


def _points_for(key: str, choice: str) -> float:
    spec = FACTORS[key]
    if choice not in spec["options"]:
        raise ValueError(f"Invalid {key} selection: {choice!r}")
    idx = spec["options"].index(choice)
    return float(spec["points"][idx])


def score_phosphorus_index(selections: dict[str, str], region: str = "east") -> PhosphorusIndexResult:
    missing = [k for k in FACTOR_ORDER if not selections.get(k)]
    if missing:
        raise ValueError("Place an X in every site-characteristic row (Excel COUNTA check).")

    factors = []
    total = 0.0
    for key in FACTOR_ORDER:
        choice = selections[key]
        pts = _points_for(key, choice)
        factors.append(
            FactorScore(key=key, label=FACTORS[key]["label"], choice=choice, points=pts)
        )
        total += pts

    # Excel ROUND is not applied to the PI total; keep exact binary floats via 2-decimal agronomic display
    total = round(total, 10)
    return PhosphorusIndexResult(
        factors=tuple(factors),
        total=total,
        classification=classify_total(total),
        region=region,
    )
