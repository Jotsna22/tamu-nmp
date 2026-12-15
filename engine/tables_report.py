"""Excel Tables sheet — print view for /plan/summary (go_Tables).

Builds field rows and Table 1 nutrient summary from plan entries.
Full Excel Tables has ~1,100 formulas; this mirrors the printed layout.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime
from typing import Any

from engine.buffers import BufferError, build_fields, totals
from engine.manure import effluent_nutrients, moisture_from_dry_matter, solids_nutrients
from engine.models import PlanState
from engine.routing import plan_destination

PLAN_VERSION = "590 Organic Nutrient Management Plan V 5.0"
BLANK_ROWS = 12


@dataclass
class TableFieldRow:
    field_no: str = ""
    acres: str = ""
    total_acres: str = ""
    crop: str = ""
    pi_class: str = ""
    soil_test_p: str = ""
    annual_biennial: str = ""
    max_rate: str = ""
    max_field: str = ""
    planned_rate: str = ""
    planned_pct: str = ""
    planned_field: str = ""
    fs: str = ""
    fb: str = ""
    rfb: str = ""
    olea: str = ""
    buffer_acres: str = ""
    awc: str = ""
    texture: str = ""


@dataclass
class TablesView:
    plan_version: str
    printed_on: str
    waste_type: str
    animal_count: str
    effluent_acre_inches: str
    effluent_irrigated: str
    solids_tons: str
    effluent_n_yr: str = ""
    effluent_p_yr: str = ""
    effluent_k_yr: str = ""
    effluent_n_1000: str = ""
    effluent_p_1000: str = ""
    effluent_k_1000: str = ""
    effluent_n_ac_in: str = ""
    effluent_p_ac_in: str = ""
    effluent_k_ac_in: str = ""
    solids_n_ton: str = ""
    solids_p_ton: str = ""
    solids_k_ton: str = ""
    solids_n_yr: str = ""
    solids_p_yr: str = ""
    solids_k_yr: str = ""
    total_app_acres: float = 0.0
    total_field_acres: float = 0.0
    total_buffer_acres: float = 0.0
    destination: str = ""
    fields: list[TableFieldRow] = field(default_factory=list)


def _fmt(value: float | None, digits: int = 1) -> str:
    if value is None:
        return ""
    if abs(value) < 1e-12:
        return "0"
    return f"{value:.{digits}f}".rstrip("0").rstrip(".")


def _printed_on() -> str:
    now = datetime.now()
    try:
        return now.strftime("%-m/%-d/%y %-I:%M %p")
    except ValueError:
        return now.strftime("%m/%d/%y %I:%M %p")


def _annual_biennial(plan: PlanState) -> str:
    for value in (plan.solids_application_type, plan.effluent_application_type):
        text = (value or "").strip().lower()
        if text.startswith("a"):
            return "A"
        if text.startswith("b"):
            return "B"
    return ""


def _crop_line(plan: PlanState, pi_row: dict[str, Any] | None = None) -> tuple[str, str]:
    if pi_row:
        crop = (pi_row.get("crop") or plan.crop_name or "").strip()
        pi = (pi_row.get("classification") or "").strip()
        return crop, pi
    crop = (plan.crop_name or plan.pi_crop or "").strip()
    runoff = (plan.runoff_potential or plan.runoff_class or "").strip()
    if crop and runoff:
        return f"{crop} — {runoff}", ""
    return crop, ""


def build_tables_view(plan: PlanState) -> TablesView:
    try:
        areas = build_fields(plan.buffer_rows)
        area_tot = totals(areas)
    except BufferError:
        areas = []
        area_tot = totals([])

    pi_by_lmu = {
        str(row.get("lmu") or "").strip(): row
        for row in (plan.pi_fields or [])
        if str(row.get("lmu") or "").strip()
    }

    ab = _annual_biennial(plan)
    max_rate = (plan.solids_tons_per_acre or plan.solids_rate or "").strip()
    planned_pct = (plan.solids_rate or "").strip()
    planned_rate = (plan.solids_tons_per_acre or "").strip()

    rows: list[TableFieldRow] = []
    for area in areas:
        pi_row = pi_by_lmu.get(area.field_no)
        crop, pi = _crop_line(plan, pi_row)
        soil_p = ""
        if pi_row and pi_row.get("soil_test_p"):
            soil_p = str(pi_row.get("soil_test_p"))
        elif plan.soil_p:
            soil_p = plan.soil_p
        max_field = ""
        if max_rate:
            try:
                max_field = _fmt(float(max_rate) * area.application_acres, 2)
            except ValueError:
                max_field = ""
        planned_field = ""
        rate_for_field = planned_rate or max_rate
        if rate_for_field:
            try:
                pct = float(planned_pct) / 100.0 if planned_pct and not planned_rate else 1.0
                base = float(planned_rate) if planned_rate else float(max_rate) * pct
                planned_field = _fmt(base * area.application_acres, 2)
            except ValueError:
                planned_field = ""
        rows.append(
            TableFieldRow(
                field_no=area.field_no,
                acres=_fmt(area.application_acres, 2),
                total_acres=_fmt(area.total_acres, 2),
                crop=crop,
                pi_class=pi,
                soil_test_p=soil_p,
                annual_biennial=ab,
                max_rate=max_rate,
                max_field=max_field,
                planned_rate=planned_rate or max_rate,
                planned_pct=planned_pct,
                planned_field=planned_field,
                fs=_fmt(area.fs, 2),
                fb=_fmt(area.fb, 2),
                rfb=_fmt(area.rfb, 2),
                olea=_fmt(area.olea, 2),
                buffer_acres=_fmt(area.total_buffer_acres, 2),
                awc=(plan.available_water_capacity or plan.water_holding_capacity or "").strip(),
                texture=(plan.soil_texture or "").strip(),
            )
        )

    while len(rows) < BLANK_ROWS:
        rows.append(TableFieldRow())

    # Table 1 nutrient availability
    effluent_ac_in = ""
    if plan.effluent_acre_feet not in ("", None):
        try:
            effluent_ac_in = _fmt(float(plan.effluent_acre_feet) * 12.0, 2)
        except ValueError:
            effluent_ac_in = str(plan.effluent_acre_feet)

    solids_tons = (plan.dry_tons_solids or plan.litter_feed_tons or plan.biosolid_dry_tons or "").strip()

    eff_n = eff_p = eff_k = None
    try:
        if plan.effluent_n not in ("", None):
            load = effluent_nutrients(plan.effluent_n, plan.effluent_p, plan.effluent_k)
            eff_n, eff_p, eff_k = load.n, load.p2o5, load.k2o
    except (TypeError, ValueError):
        pass

    sol_n = sol_p = sol_k = None
    try:
        moisture = plan.solids_moisture or plan.biosolid_moisture or ""
        if plan.litter_dry_matter not in ("", None) and not moisture:
            moisture = str(moisture_from_dry_matter(plan.litter_dry_matter))
        n = plan.solids_n or plan.litter_n or plan.biosolid_n
        p = plan.solids_p or plan.litter_p or plan.biosolid_p
        k = plan.solids_k or plan.litter_k or plan.biosolid_k
        if n not in ("", None):
            load = solids_nutrients(n, p, k, moisture or "25")
            sol_n, sol_p, sol_k = load.n, load.p2o5, load.k2o
    except (TypeError, ValueError):
        pass

    solids_n_yr = solids_p_yr = solids_k_yr = ""
    if solids_tons and sol_n is not None:
        try:
            tons = float(solids_tons)
            solids_n_yr = _fmt(sol_n * tons, 1)
            solids_p_yr = _fmt(sol_p * tons, 1)
            solids_k_yr = _fmt(sol_k * tons, 1)
        except ValueError:
            pass

    effluent_n_yr = effluent_p_yr = effluent_k_yr = ""
    if effluent_ac_in and eff_n is not None:
        try:
            inches = float(effluent_ac_in)
            effluent_n_yr = _fmt(eff_n * inches, 1)
            effluent_p_yr = _fmt(eff_p * inches, 1)
            effluent_k_yr = _fmt(eff_k * inches, 1)
        except ValueError:
            pass

    # lb/1000 gal ≈ lb/acre-inch / 27.154
    def per_1000(v: float | None) -> str:
        if v is None:
            return ""
        return _fmt(v / 27.154, 2)

    return TablesView(
        plan_version=PLAN_VERSION,
        printed_on=_printed_on(),
        waste_type=(plan.waste_type or "").strip(),
        animal_count=(plan.animal_count or "").strip(),
        effluent_acre_inches=effluent_ac_in,
        effluent_irrigated=effluent_ac_in,
        solids_tons=solids_tons,
        effluent_n_yr=effluent_n_yr,
        effluent_p_yr=effluent_p_yr,
        effluent_k_yr=effluent_k_yr,
        effluent_n_1000=per_1000(eff_n),
        effluent_p_1000=per_1000(eff_p),
        effluent_k_1000=per_1000(eff_k),
        effluent_n_ac_in=_fmt(eff_n, 2) if eff_n is not None else "",
        effluent_p_ac_in=_fmt(eff_p, 2) if eff_p is not None else "",
        effluent_k_ac_in=_fmt(eff_k, 2) if eff_k is not None else "",
        solids_n_ton=_fmt(sol_n, 2) if sol_n is not None else "",
        solids_p_ton=_fmt(sol_p, 2) if sol_p is not None else "",
        solids_k_ton=_fmt(sol_k, 2) if sol_k is not None else "",
        solids_n_yr=solids_n_yr,
        solids_p_yr=solids_p_yr,
        solids_k_yr=solids_k_yr,
        total_app_acres=area_tot.application_acres,
        total_field_acres=area_tot.total_acres,
        total_buffer_acres=area_tot.total_buffer_acres,
        destination=plan_destination(plan) if plan.waste_type else "",
        fields=rows,
    )
