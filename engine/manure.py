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


def _num_or_none(value) -> float | None:
    if value in ("", None, "N/A", "n/a"):
        return None
    try:
        return float(value)
    except (TypeError, ValueError):
        return None


def _fmt3(value: float | None) -> str:
    if value is None:
        return "0.000"
    return f"{value:.3f}"


def _fmt0(value: float | None) -> str:
    if value is None:
        return "0"
    if abs(value - round(value)) < 1e-9:
        return str(int(round(value)))
    return f"{value:.3f}"


def _display_pct(value) -> str:
    if value in ("", None):
        return "0"
    return str(value).strip() or "0"


@dataclass(frozen=True)
class ManureBlock:
    title: str
    subtitle: str
    element_label: str
    moisture_note: str
    calc_notes: tuple[str, str, str]
    n_pct: str
    p_pct: str
    k_pct: str
    moisture: str
    n_out: str
    p_out: str
    k_out: str
    n_unit: str
    p_unit: str
    k_unit: str
    out_header: str = "lbs/1000 gal"


@dataclass(frozen=True)
class ManureView:
    plan_version: str
    farm_name: str
    effluent: ManureBlock
    solids: ManureBlock
    litter_complete: ManureBlock
    litter_cake: ManureBlock
    biosolids: ManureBlock


def build_manure_view(plan) -> ManureView:
    """Excel Manure sheet — linked analysis values and conversion results."""
    from engine.models import PlanState

    assert isinstance(plan, PlanState)

    calc_liquid = (
        "(% N minus 20% estimated application loss) multiplied by (8340 lb/ 1000 gal plus % solid)",
        "(% P multiplied by 2.29 to convert P to P2O5) multiplied by (8340 lb/1000 gal plus % solid)",
        "(% K multiplied by 1.2 to convert K to K2O) multiplied by (8340 lb/1000 gal plus % solid)",
    )
    calc_solid = (
        "(% N minus 20% estimated application loss) multiplied by (2000 lb minus % moisture)",
        "(% P multiplied by 2.29 to convert P to P2O5) multiplied by (2000 lb minus % moisture)",
        "(% K multiplied by 1.2 to convert K to K2O) multiplied by (2000 lb minus % moisture)",
    )
    calc_litter = (
        "(% N minus 20% estimated application loss) multiplied by (2000 minus % moisture)",
        "(% P multiplied by 2.29 to convert P to P2O5) multiplied by (2000 minus % moisture)",
        "(% K multiplied by 1.2 to convert K to K2O) multiplied by (2000 minus % moisture)",
    )

    # Effluent — Manure!F9:F11 (lbs / 1000 gal)
    en = _num_or_none(plan.effluent_n)
    ep = _num_or_none(plan.effluent_p)
    ek = _num_or_none(plan.effluent_k)
    em = _num_or_none(plan.effluent_moisture)
    try:
        eff = effluent_nutrients(en, ep, ek) if en is not None and ep is not None and ek is not None else None
    except ValueError:
        eff = None
    effluent = ManureBlock(
        title="CONVERSION OF PERCENT ELEMENTAL CONCENTRATION TO",
        subtitle="POUNDS OF OXIDE FORM PER 1000 gallons of effluent",
        element_label="Effluent Analysis",
        moisture_note="*  Use % moisture as shown on effluent Analysis report  or  assume 99.5%.",
        calc_notes=calc_liquid,
        n_pct=_display_pct(plan.effluent_n),
        p_pct=_display_pct(plan.effluent_p),
        k_pct=_display_pct(plan.effluent_k),
        moisture=_display_pct(plan.effluent_moisture if plan.effluent_moisture not in ("", None) else (em if em is not None else "0")),
        n_out=_fmt3(eff.n if eff else 0.0),
        p_out=_fmt3(eff.p2o5 if eff else 0.0),
        k_out=_fmt3(eff.k2o if eff else 0.0),
        n_unit="lbs N/1000 gallons effluent",
        p_unit="lbs P2O5/1000 gallons effluent",
        k_unit="lbs K2O/1000 gallons effluent",
        out_header="lbs/1000 gal",
    )

    # Solids — Manure!F27:F29
    sn = _num_or_none(plan.solids_n)
    sp = _num_or_none(plan.solids_p)
    sk = _num_or_none(plan.solids_k)
    sm = _num_or_none(plan.solids_moisture)
    try:
        sol = (
            solids_nutrients(sn, sp, sk, sm if sm is not None else 30)
            if sn is not None and sp is not None and sk is not None
            else None
        )
    except ValueError:
        sol = None
    solids = ManureBlock(
        title="CONVERSION OF PERCENT ELEMENTAL CONCENTRATION TO",
        subtitle="POUNDS OF FERTILIZER FORM PER Ton Solid",
        element_label="Effluent Analysis",
        moisture_note="*  Use % moisture as shown on effluent Analysis report  or  assume 30%.",
        calc_notes=calc_solid,
        n_pct=_display_pct(plan.solids_n),
        p_pct=_display_pct(plan.solids_p),
        k_pct=_display_pct(plan.solids_k),
        moisture=_display_pct(plan.solids_moisture if plan.solids_moisture not in ("", None) else "0"),
        n_out=_fmt3(sol.n if sol else 0.0),
        p_out=_fmt3(sol.p2o5 if sol else 0.0),
        k_out=_fmt3(sol.k2o if sol else 0.0),
        n_unit="lbs N/ton solid",
        p_unit="lbs P2O5/ton solid",
        k_unit="lbs K2O/ton solid",
        out_header="lbs/ton",
    )

    # Litter COMPLETE — moisture from dry matter (LitterInfo!B11), default display 100 when blank like Excel cache
    litter_moisture = ""
    if plan.litter_dry_matter not in ("", None):
        try:
            litter_moisture = str(moisture_from_dry_matter(plan.litter_dry_matter))
        except (TypeError, ValueError):
            litter_moisture = ""
    lm = _num_or_none(litter_moisture)
    ln = _num_or_none(plan.litter_n)
    lp = _num_or_none(plan.litter_p)
    lk = _num_or_none(plan.litter_k)
    try:
        lit = (
            solids_nutrients(ln, lp, lk, lm if lm is not None else 25)
            if ln is not None and lp is not None and lk is not None
            else None
        )
    except ValueError:
        lit = None
    litter_complete = ManureBlock(
        title="CONVERSION OF PERCENT ELEMENTAL CONCENTRATION TO",
        subtitle="POUNDS OF OXIDE FORM PER TON OF LITTER",
        element_label="Litter Analysis",
        moisture_note="*  Use % moisture as shown on Litter Analysis report  or  assume 25%.",
        calc_notes=calc_litter,
        n_pct=_display_pct(plan.litter_n),
        p_pct=_display_pct(plan.litter_p),
        k_pct=_display_pct(plan.litter_k),
        moisture=_display_pct(litter_moisture if litter_moisture else "100"),
        n_out=_fmt0(lit.n if lit else 0.0),
        p_out=_fmt0(lit.p2o5 if lit else 0.0),
        k_out=_fmt0(lit.k2o if lit else 0.0),
        n_unit="lbs N/ton litter",
        p_unit="lbs P2O5/ton litter",
        k_unit="lbs K2O/ton litter",
        out_header="lbs/ton",
    )

    # Cake
    cake_moisture = ""
    if plan.cake_dry_matter not in ("", None):
        try:
            cake_moisture = str(moisture_from_dry_matter(plan.cake_dry_matter))
        except (TypeError, ValueError):
            cake_moisture = ""
    cm = _num_or_none(cake_moisture)
    cn = _num_or_none(plan.cake_n)
    cp = _num_or_none(plan.cake_p)
    ck = _num_or_none(plan.cake_k)
    try:
        cake = (
            solids_nutrients(cn, cp, ck, cm if cm is not None else 45)
            if cn is not None and cp is not None and ck is not None
            else None
        )
    except ValueError:
        cake = None
    litter_cake = ManureBlock(
        title="CAKE",
        subtitle="",
        element_label="Litter Analysis",
        moisture_note="*  Use % moisture as shown on Litter Analysis report  or  assume 45%.",
        calc_notes=calc_litter,
        n_pct=_display_pct(plan.cake_n),
        p_pct=_display_pct(plan.cake_p),
        k_pct=_display_pct(plan.cake_k),
        moisture=_display_pct(cake_moisture if cake_moisture else "100"),
        n_out=_fmt0(cake.n if cake else 0.0),
        p_out=_fmt0(cake.p2o5 if cake else 0.0),
        k_out=_fmt0(cake.k2o if cake else 0.0),
        n_unit="lbs N/ton litter",
        p_unit="lbs P2O5/ton litter",
        k_unit="lbs K2O/ton litter",
        out_header="lbs/ton",
    )

    # Biosolids
    bn = _num_or_none(plan.biosolid_n)
    bp = _num_or_none(plan.biosolid_p)
    bk = _num_or_none(plan.biosolid_k)
    bm = _num_or_none(plan.biosolid_moisture)
    try:
        bio = (
            solids_nutrients(bn, bp, bk, bm if bm is not None else 0)
            if bn is not None and bp is not None and bk is not None and bm is not None
            else None
        )
    except ValueError:
        bio = None
    biosolids = ManureBlock(
        title="CONVERSION OF PERCENT ELEMENTAL CONCENTRATION TO",
        subtitle="POUNDS OF OXIDE FORM PER TON OF BIOSOLIDS",
        element_label="Litter Analysis",
        moisture_note="*  Use % moisture as shown on Biosolids Analysis report.",
        calc_notes=calc_litter,
        n_pct=_display_pct(plan.biosolid_n),
        p_pct=_display_pct(plan.biosolid_p),
        k_pct=_display_pct(plan.biosolid_k),
        moisture=_display_pct(plan.biosolid_moisture if plan.biosolid_moisture not in ("", None) else "0"),
        n_out=_fmt3(bio.n if bio else 0.0),
        p_out=_fmt3(bio.p2o5 if bio else 0.0),
        k_out=_fmt3(bio.k2o if bio else 0.0),
        n_unit="lbs N/ton",
        p_unit="lbs P2O5/ton",
        k_unit="lbs K2O/ton",
        out_header="lbs/ton",
    )

    return ManureView(
        plan_version="590 Organic Nutrient Management Plan V 5.0",
        farm_name=(plan.farm_name or "").strip(),
        effluent=effluent,
        solids=solids,
        litter_complete=litter_complete,
        litter_cake=litter_cake,
        biosolids=biosolids,
    )
