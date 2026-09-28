"""Manure / effluent nutrient conversions from the Manure sheet.

Excel originals (Manure!F9:F11 liquid, F27:F29 solids):

    liquid N   = ((N%/100 * (62.43/7.48) * 27154) / 27.154) * 80%
    liquid P2O5 = (P%/100 * (62.43/7.48) * 27154 * 2.29) / 27.154
    liquid K2O  = (K%/100 * (62.43/7.48) * 27154 * 1.2) / 27.154

    solids N    = (N% * 0.8 / 100) * (2000 - 2000 * moisture%/100)
    solids P2O5 = (P% * 2.29 / 100) * (2000 - 2000 * moisture%/100)
    solids K2O  = (K% * 1.2 / 100) * (2000 - 2000 * moisture%/100)

AFOInfo!B11 gallons = acre-feet * 12 * 27154
"""

from __future__ import annotations

from dataclasses import dataclass

LB_PER_FT3 = 62.43
GAL_PER_FT3 = 7.48
GAL_PER_ACRE_INCH = 27154.0
ACRE_INCHES_PER_ACRE_FOOT = 12.0

N_AVAILABILITY = 0.80
P_TO_P2O5 = 2.29
K_TO_K2O = 1.2
LB_PER_WET_TON = 2000.0


@dataclass(frozen=True)
class NutrientLoad:
    n: float
    p2o5: float
    k2o: float
    units: str


def _require_number(value, label: str) -> float:
    if value in ("", None, "N/A", "n/a"):
        raise ValueError(f"{label} is required (Excel treats N/A as a skip).")
    return float(value)


def effluent_nutrients(n_pct, p_pct, k_pct) -> NutrientLoad:
    """Pounds of available N, P2O5, and K2O per acre-inch of effluent."""
    n = _require_number(n_pct, "Effluent N %")
    p = _require_number(p_pct, "Effluent P %")
    k = _require_number(k_pct, "Effluent K %")
    density_gal = LB_PER_FT3 / GAL_PER_FT3
    n_lb = ((n / 100.0 * density_gal * GAL_PER_ACRE_INCH) / 27.154) * N_AVAILABILITY
    p_lb = (p / 100.0 * density_gal * GAL_PER_ACRE_INCH * P_TO_P2O5) / 27.154
    k_lb = (k / 100.0 * density_gal * GAL_PER_ACRE_INCH * K_TO_K2O) / 27.154
    return NutrientLoad(n=n_lb, p2o5=p_lb, k2o=k_lb, units="lb / acre-inch")


def solids_nutrients(n_pct, p_pct, k_pct, moisture_pct) -> NutrientLoad:
    """Pounds of available N, P2O5, and K2O per wet ton of solids."""
    n = _require_number(n_pct, "Solids N %")
    p = _require_number(p_pct, "Solids P %")
    k = _require_number(k_pct, "Solids K %")
    moisture = _require_number(moisture_pct, "Moisture %")
    dry_lb = LB_PER_WET_TON - (LB_PER_WET_TON * moisture / 100.0)
    n_lb = (n * N_AVAILABILITY / 100.0) * dry_lb
    p_lb = (p * P_TO_P2O5 / 100.0) * dry_lb
    k_lb = (k * K_TO_K2O / 100.0) * dry_lb
    return NutrientLoad(n=n_lb, p2o5=p_lb, k2o=k_lb, units="lb / wet ton")


def gallons_from_acre_feet(acre_feet) -> float:
    """AFOInfo!B11 = B10 * 12 * 27154."""
    return float(acre_feet) * ACRE_INCHES_PER_ACRE_FOOT * GAL_PER_ACRE_INCH


def moisture_from_dry_matter(dry_matter_pct) -> float:
    """LitterInfo calculated moisture = 100 − dry matter."""
    return 100.0 - float(dry_matter_pct)
