"""ActualAppl — document actual application vs planned rates.

Excel ActualAppl print (landscape A9:N35) columns:

  A Field No.
  B Acres
  C Crop Management and PI runoff potential
  D Max Annual P2O5 (lbs/ac)
  E Annual/Biennial (A/B)
  F Max. Solids or Litter (tons/ac)
  G Max. Appl. Per field (tons) = B*F
  H Max. Effluent / ac   (blank when unused)
  I Max. Effluent / field = B*H
  J Actual N Applied (lbs/ac)   from amount M
  K Actual P2O5 Applied (lbs/ac)
  L Actual K2O Applied (lbs/ac)
  M Actual Application Per field (tons, gals. or ac in)  ← user
  N Actual Yield  ← user
"""

from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime

from engine.buffers import BufferError, build_fields
from engine.manure import effluent_nutrients, moisture_from_dry_matter, solids_nutrients
from engine.models import PlanState

ACTUAL_APPL_KEYS = (
    "field_no",
    "acres",
    "crop",
    "max_p2o5",
    "annual_biennial",
    "max_rate",
    "max_effluent",
    "actual_amount",
    "actual_yield",
    "material",
    "yield_unit",
    "notes",
)

DEFAULT_ROWS = 12
PLAN_VERSION = "590 Organic Nutrient Management Plan V 5.0"


@dataclass(frozen=True)
class NutrientRate:
    n: float
    p2o5: float
    k2o: float
    units: str
    label: str


@dataclass(frozen=True)
class ActualApplRow:
    field_no: str
    acres: float
    crop: str
    max_p2o5: str
    annual_biennial: str
    material: str
    max_rate: float | None
    max_field: float | None
    max_effluent: float | None
    max_effluent_field: float | None
    actual_amount: float | None
    actual_yield: str
    yield_unit: str
    notes: str
    n_lb_ac: float | None
    p2o5_lb_ac: float | None
    k2o_lb_ac: float | None
    under_max: bool | None


@dataclass(frozen=True)
class ActualApplView:
    farm_label: str
    waste_type: str
    permit_label: str
    plan_version: str
    documented_on: str
    rate: NutrientRate | None
    amount_unit: str
    show_effluent_cols: bool
    effluent_ac_header: str
    effluent_field_header: str
    rows: list[ActualApplRow | None]


def _num(value) -> float | None:
    if value in ("", None):
        return None
    try:
        return float(value)
    except (TypeError, ValueError):
        return None


def _blank_row() -> dict[str, str]:
    return {key: "" for key in ACTUAL_APPL_KEYS}


def _printed_on() -> str:
    now = datetime.now()
    try:
        return now.strftime("%-m/%-d/%y %-I:%M %p")
    except ValueError:
        return now.strftime("%m/%d/%y %I:%M %p")


def default_material(plan: PlanState) -> str:
    waste = (plan.waste_type or "").strip()
    if waste == "Dry Poultry":
        return "Litter / cake (tons)"
    if waste == "Biosolids":
        return "Biosolids (tons)"
    if (plan.effluent_solids_type or "").strip().upper() == "E":
        return "Effluent (acre-inches)"
    if waste in ("Egg Operation", "Other AFO-CAFO Waste Plan"):
        app = (plan.application_type or "").strip()
        if app == "Effluent Only":
            return "Effluent (acre-inches)"
        return "Solids (tons)"
    return "Solids (tons)"


def amount_unit_for(material: str) -> str:
    if "Effluent" in material:
        return "acre-inches / gallons (field total)"
    return "tons (field total)"


def uses_effluent(plan: PlanState) -> bool:
    if (plan.effluent_solids_type or "").strip().upper() == "E":
        return True
    app = (plan.application_type or "").lower()
    if "effluent" in app or "both" in app:
        return True
    if (plan.waste_type or "").strip() == "Egg Operation":
        return True
    return bool(
        (plan.effluent_rate or "").strip()
        or (plan.effluent_planned_amount or "").strip()
        or (plan.effluent_units or "").strip()
    )


def effluent_headers(plan: PlanState) -> tuple[str, str]:
    units = (plan.effluent_units or "").strip().lower()
    if units == "gallons":
        return (
            "Max Effluent Gallons / Acre",
            "Max Effluent Gallons / Field",
        )
    return (
        "Max. Effluent to be Applied (ac in/ac)",
        "Max. Effluent to be Applied (/ Field)",
    )


def analysis_rate(plan: PlanState, material: str) -> NutrientRate | None:
    try:
        if "Effluent" in material:
            load = effluent_nutrients(
                plan.effluent_n or plan.litter_n,
                plan.effluent_p or plan.litter_p,
                plan.effluent_k or plan.litter_k,
            )
            return NutrientRate(load.n, load.p2o5, load.k2o, load.units, "from effluent analysis")

        if "Biosolid" in material:
            moisture = plan.biosolid_moisture
            load = solids_nutrients(plan.biosolid_n, plan.biosolid_p, plan.biosolid_k, moisture)
            return NutrientRate(load.n, load.p2o5, load.k2o, load.units, "from biosolids analysis")

        if "Litter" in material:
            moisture = ""
            if plan.litter_dry_matter not in ("", None):
                moisture = str(moisture_from_dry_matter(plan.litter_dry_matter))
            load = solids_nutrients(
                plan.litter_n,
                plan.litter_p,
                plan.litter_k,
                moisture or plan.solids_moisture or "25",
            )
            return NutrientRate(load.n, load.p2o5, load.k2o, load.units, "from litter analysis")

        load = solids_nutrients(
            plan.solids_n or plan.litter_n or plan.biosolid_n,
            plan.solids_p or plan.litter_p or plan.biosolid_p,
            plan.solids_k or plan.litter_k or plan.biosolid_k,
            plan.solids_moisture or plan.biosolid_moisture or "25",
        )
        return NutrientRate(load.n, load.p2o5, load.k2o, load.units, "from solids analysis")
    except (TypeError, ValueError):
        return None


def planned_max_rate(plan: PlanState, material: str) -> float | None:
    if "Effluent" in material:
        return _num(plan.effluent_planned_amount or plan.effluent_rate)
    return _num(plan.solids_tons_per_acre or plan.solids_rate)


def planned_effluent_rate(plan: PlanState) -> float | None:
    return _num(plan.effluent_planned_amount or plan.effluent_rate)


def annual_biennial_code(plan: PlanState) -> str:
    for value in (plan.solids_application_type, plan.effluent_application_type):
        text = (value or "").strip().lower()
        if text.startswith("a"):
            return "A"
        if text.startswith("b"):
            return "B"
    return ""


def crop_display(plan: PlanState, crop: str = "") -> str:
    base = (crop or plan.crop_name or plan.pi_crop or "").strip()
    runoff = (plan.runoff_potential or plan.p_runoff_potential or plan.runoff_class or "").strip()
    if base and runoff and runoff.lower() not in base.lower():
        return f"{base} — {runoff}"
    return base


def seed_rows(plan: PlanState) -> list[dict[str, str]]:
    """Prefer saved ActualAppl rows; otherwise seed from Buffers (+ crop if one)."""
    if plan.actual_appl_rows:
        rows = [dict(_blank_row(), **{k: str(v or "") for k, v in row.items() if k in ACTUAL_APPL_KEYS}) for row in plan.actual_appl_rows]
    else:
        rows = []
        material = default_material(plan)
        max_rate = planned_max_rate(plan, material)
        max_rate_s = f"{max_rate:g}" if max_rate is not None else ""
        max_eff = planned_effluent_rate(plan) if uses_effluent(plan) else None
        max_eff_s = f"{max_eff:g}" if max_eff is not None else ""
        ab = annual_biennial_code(plan)
        crop = crop_display(plan)
        try:
            fields = build_fields(plan.buffer_rows)
        except BufferError:
            fields = []
        for field in fields:
            rows.append(
                {
                    **_blank_row(),
                    "field_no": field.field_no,
                    "acres": f"{field.application_acres:g}",
                    "crop": crop,
                    "annual_biennial": ab,
                    "material": material,
                    "max_rate": max_rate_s if "Effluent" not in material else "",
                    "max_effluent": max_eff_s if uses_effluent(plan) else "",
                }
            )
        if not rows:
            rows.append(
                {
                    **_blank_row(),
                    "field_no": (plan.lmu_field or plan.pi_lmu or "").strip(),
                    "acres": (plan.appl_area_acres or "").strip(),
                    "crop": crop,
                    "annual_biennial": ab,
                    "material": material,
                    "max_rate": max_rate_s if "Effluent" not in material else "",
                    "max_effluent": max_eff_s if uses_effluent(plan) else "",
                }
            )

    while len(rows) < DEFAULT_ROWS:
        rows.append(_blank_row())
    return rows


def _row_view(row: dict[str, str], rate: NutrientRate | None) -> ActualApplRow | None:
    if not any(str(row.get(key) or "").strip() for key in ACTUAL_APPL_KEYS):
        return None

    acres = _num(row.get("acres")) or 0.0
    max_rate = _num(row.get("max_rate"))
    max_effluent = _num(row.get("max_effluent"))
    amount = _num(row.get("actual_amount"))
    material = (row.get("material") or "").strip() or "Solids (tons)"

    max_field = None if max_rate is None or acres <= 0 else max_rate * acres
    max_effluent_field = None if max_effluent is None or acres <= 0 else max_effluent * acres

    n_lb = p_lb = k_lb = None
    if rate is not None and amount is not None and acres > 0:
        n_lb = rate.n * amount / acres
        p_lb = rate.p2o5 * amount / acres
        k_lb = rate.k2o * amount / acres

    under_max = None
    limit = max_field if max_field is not None else max_effluent_field
    if amount is not None and limit is not None:
        under_max = amount <= limit + 1e-9

    return ActualApplRow(
        field_no=(row.get("field_no") or "").strip(),
        acres=acres,
        crop=(row.get("crop") or "").strip(),
        max_p2o5=(row.get("max_p2o5") or "").strip(),
        annual_biennial=(row.get("annual_biennial") or "").strip(),
        material=material,
        max_rate=max_rate,
        max_field=max_field,
        max_effluent=max_effluent,
        max_effluent_field=max_effluent_field,
        actual_amount=amount,
        actual_yield=(row.get("actual_yield") or "").strip(),
        yield_unit=(row.get("yield_unit") or "").strip(),
        notes=(row.get("notes") or "").strip(),
        n_lb_ac=n_lb,
        p2o5_lb_ac=p_lb,
        k2o_lb_ac=k_lb,
        under_max=under_max,
    )


def build_view(plan: PlanState, rows: list[dict[str, str]] | None = None) -> ActualApplView:
    raw = rows if rows is not None else seed_rows(plan)
    material = next(
        ((r.get("material") or "").strip() for r in raw if (r.get("material") or "").strip()),
        default_material(plan),
    )
    rate = analysis_rate(plan, material)
    farm = (plan.farm_name or "—").strip() or "—"
    permit = ""
    if (plan.tceq_permitted or "").strip() == "Yes" and (plan.permit_number or "").strip():
        permit = f"Permit #: {plan.permit_number.strip()}"
    elif (plan.permit_number or "").strip():
        permit = f"Permit #: {plan.permit_number.strip()}"
    show_eff = uses_effluent(plan)
    eff_ac, eff_field = effluent_headers(plan)
    viewed = [_row_view(row, analysis_rate(plan, (row.get("material") or material))) for row in raw]
    return ActualApplView(
        farm_label=farm,
        waste_type=(plan.waste_type or "").strip(),
        permit_label=permit,
        plan_version=PLAN_VERSION,
        documented_on=_printed_on(),
        rate=rate,
        amount_unit=amount_unit_for(material),
        show_effluent_cols=show_eff,
        effluent_ac_header=eff_ac,
        effluent_field_header=eff_field,
        rows=viewed,
    )


def parse_form_rows(columns: dict[str, list[str]]) -> list[dict[str, str]]:
    count = max((len(values) for values in columns.values()), default=0)
    rows = []
    for i in range(count):
        row = {
            key: str(columns[key][i]).strip() if i < len(columns.get(key, [])) else ""
            for key in ACTUAL_APPL_KEYS
        }
        if any(row.values()):
            rows.append(row)
    return rows
