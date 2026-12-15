"""BiosolidPlan printed NMP document helpers.

Layout follows the Excel BiosolidPlan printout
(legacy/extracted/BiosolidPlan_print.pdf). Values come from General / BioInfo /
Buffers / PI / AdjSolids. Numeric table engines that still live in CIS / Tables
show 0 until those sheets are fully ported.
"""

from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime

from engine.buffers import BufferError, build_fields, totals
from engine.cover import PLAN_BASED_ON
from engine.manure import solids_nutrients
from engine.models import PlanState


def _z(value) -> str:
    text = str(value or "").strip()
    return text if text else "0"


def _num(value) -> float:
    try:
        if value in ("", None):
            return 0.0
        return float(value)
    except (TypeError, ValueError):
        return 0.0


def _stamp(now: datetime) -> str:
    hour = now.strftime("%I").lstrip("0") or "0"
    return f"{now.month}/{now.day}/{now.strftime('%y')} {hour}:{now.strftime('%M %p')}"


@dataclass(frozen=True)
class BiosolidFieldRow:
    field_no: str
    acres: float
    crop: str
    soil_test_p: str
    pi_class: str
    annual_biennial: str
    max_tons_ac: float
    max_tons_field: float
    planned_tons_ac: float
    planned_tons_field: float
    pct_of_max: float
    buffer_acres: float


@dataclass(frozen=True)
class BiosolidPlanDoc:
    county: str
    farm_name: str
    permit_number: str
    planner_name: str
    biosolid_type: str
    biosolid_n: str
    biosolid_p: str
    biosolid_k: str
    biosolid_moisture: str
    biosolid_dry_tons: str
    nutrient_n: float
    nutrient_p2o5: float
    nutrient_k2o: float
    fields: list[BiosolidFieldRow]
    total_app_acres: float
    total_buffer_acres: float
    total_max_tons: float
    total_planned_tons: float
    plan_based_on: str
    printed_at: str
    tmdl: str


def build_biosolid_plan(plan: PlanState, now: datetime | None = None) -> BiosolidPlanDoc:
    stamp = now or datetime.now()

    n_lb = p_lb = k_lb = 0.0
    moisture = plan.biosolid_moisture or "25"
    try:
        load = solids_nutrients(
            plan.biosolid_n or "0",
            plan.biosolid_p or "0",
            plan.biosolid_k or "0",
            moisture if str(moisture).strip() not in ("",) else "25",
        )
        n_lb, p_lb, k_lb = load.n, load.p2o5, load.k2o
    except (TypeError, ValueError):
        pass

    try:
        areas = build_fields(plan.buffer_rows)
        area_tot = totals(areas)
    except BufferError:
        areas = []
        area_tot = totals([])

    pi_by_lmu = {str(r.get("lmu") or "").strip(): r for r in (plan.pi_fields or [])}
    max_rate = _num(plan.solids_tons_per_acre or plan.solids_rate)
    planned_rate = max_rate

    field_rows: list[BiosolidFieldRow] = []
    for area in areas:
        pi = pi_by_lmu.get(area.field_no, {})
        acres = area.application_acres
        pct = (planned_rate / max_rate * 100.0) if max_rate else 0.0
        field_rows.append(
            BiosolidFieldRow(
                field_no=area.field_no or "—",
                acres=acres,
                crop=(plan.crop_name or plan.pi_crop or pi.get("crop") or "—"),
                soil_test_p=_z(plan.soil_p or plan.pi_soil_test_p),
                pi_class=str(pi.get("classification") or "—"),
                annual_biennial="A",
                max_tons_ac=max_rate,
                max_tons_field=max_rate * acres,
                planned_tons_ac=planned_rate,
                planned_tons_field=planned_rate * acres,
                pct_of_max=pct,
                buffer_acres=area.total_buffer_acres,
            )
        )

    if not field_rows and (plan.lmu_field or plan.pi_lmu or plan.appl_area_acres):
        acres = _num(plan.appl_area_acres)
        pct = (planned_rate / max_rate * 100.0) if max_rate else 0.0
        field_rows.append(
            BiosolidFieldRow(
                field_no=_z(plan.lmu_field or plan.pi_lmu),
                acres=acres,
                crop=_z(plan.crop_name or plan.pi_crop),
                soil_test_p=_z(plan.soil_p or plan.pi_soil_test_p),
                pi_class="—",
                annual_biennial="A",
                max_tons_ac=max_rate,
                max_tons_field=max_rate * acres,
                planned_tons_ac=planned_rate,
                planned_tons_field=planned_rate * acres,
                pct_of_max=pct,
                buffer_acres=0.0,
            )
        )

    biosolid_type = plan.biosolid_type or ""
    if biosolid_type == "Other" and plan.biosolid_other:
        biosolid_type = f"Other — {plan.biosolid_other}"

    return BiosolidPlanDoc(
        county=_z(plan.county),
        farm_name=_z(plan.farm_name),
        permit_number=_z(plan.permit_number),
        planner_name=_z(plan.planner_name),
        biosolid_type=_z(biosolid_type),
        biosolid_n=_z(plan.biosolid_n),
        biosolid_p=_z(plan.biosolid_p),
        biosolid_k=_z(plan.biosolid_k),
        biosolid_moisture=_z(plan.biosolid_moisture),
        biosolid_dry_tons=_z(plan.biosolid_dry_tons),
        nutrient_n=n_lb,
        nutrient_p2o5=p_lb,
        nutrient_k2o=k_lb,
        fields=field_rows,
        total_app_acres=area_tot.application_acres if areas else sum(f.acres for f in field_rows),
        total_buffer_acres=area_tot.total_buffer_acres if areas else sum(f.buffer_acres for f in field_rows),
        total_max_tons=sum(f.max_tons_field for f in field_rows),
        total_planned_tons=sum(f.planned_tons_field for f in field_rows),
        plan_based_on=PLAN_BASED_ON,
        printed_at=_stamp(stamp),
        tmdl=_z(plan.tmdl),
    )
