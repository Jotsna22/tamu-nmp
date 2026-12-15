"""WetDryPlan printed NMP document helpers.

Layout follows the Excel WetDryPlan printout
(legacy/extracted/WetDryPlan_print.pdf). AFO/CAFO operations applying both effluent and solids;
numeric table engines that still live in CIS / AdjEff / AdjSolids / Tables show
0 until those sheets are fully ported. Identity and operation narrative are
filled from General / AFOInfo / AnalysisInfo / Buffers / PI.
"""

from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime

from engine.buffers import BufferError, build_fields, totals
from engine.cover import PLAN_BASED_ON
from engine.manure import effluent_nutrients, solids_nutrients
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
class WetDryFieldRow:
    field_no: str
    acres: float
    crop: str
    soil_test_p: str
    pi_class: str
    annual_biennial: str
    max_solids_tons_ac: float
    max_solids_tons_field: float
    planned_solids_tons_ac: float
    planned_solids_tons_field: float
    pct_of_max_solids: float
    max_effluent_rate: float
    planned_effluent_rate: float
    awc: str
    soil_texture: str


@dataclass(frozen=True)
class WetDryPlanDoc:
    county: str
    farm_name: str
    permit_number: str
    planner_name: str
    plan_year: str
    animal_count: str
    animal_weight: str
    days_confined: str
    hours_confined: str
    effluent_source: str
    solids_source: str
    effluent_n: str
    effluent_p: str
    effluent_k: str
    solids_n: str
    solids_p: str
    solids_k: str
    solids_moisture: str
    nutrient_effluent_n: float
    nutrient_effluent_p2o5: float
    nutrient_effluent_k2o: float
    nutrient_solids_n: float
    nutrient_solids_p2o5: float
    nutrient_solids_k2o: float
    effluent_acre_feet: str
    effluent_units: str
    dry_tons_solids: str
    fields: list[WetDryFieldRow]
    total_app_acres: float
    total_max_solids_tons: float
    total_planned_solids_tons: float
    plan_based_on: str
    printed_at: str
    tmdl: str
    dead_bird_disposal: str


def build_wet_dry_plan(plan: PlanState, now: datetime | None = None) -> WetDryPlanDoc:
    stamp = now or datetime.now()

    eff_n = eff_p = eff_k = 0.0
    try:
        load = effluent_nutrients(
            plan.effluent_n or "0",
            plan.effluent_p or "0",
            plan.effluent_k or "0",
        )
        eff_n, eff_p, eff_k = load.n, load.p2o5, load.k2o
    except (TypeError, ValueError):
        pass

    sol_n = sol_p = sol_k = 0.0
    moisture = plan.solids_moisture or "25"
    try:
        load = solids_nutrients(
            plan.solids_n or "0",
            plan.solids_p or "0",
            plan.solids_k or "0",
            moisture if str(moisture).strip() not in ("",) else "25",
        )
        sol_n, sol_p, sol_k = load.n, load.p2o5, load.k2o
    except (TypeError, ValueError):
        pass

    try:
        areas = build_fields(plan.buffer_rows)
        area_tot = totals(areas)
    except BufferError:
        areas = []
        area_tot = totals([])

    pi_by_lmu = {str(r.get("lmu") or "").strip(): r for r in (plan.pi_fields or [])}
    max_solids = _num(plan.solids_tons_per_acre or plan.solids_rate)
    planned_solids = max_solids
    max_eff = _num(plan.effluent_rate or plan.effluent_planned_amount)
    planned_eff = max_eff

    field_rows: list[WetDryFieldRow] = []
    for area in areas:
        pi = pi_by_lmu.get(area.field_no, {})
        acres = area.application_acres
        field_rows.append(
            WetDryFieldRow(
                field_no=area.field_no or "—",
                acres=acres,
                crop=(plan.crop_name or plan.pi_crop or pi.get("crop") or "—"),
                soil_test_p=_z(plan.soil_p or plan.pi_soil_test_p),
                pi_class=str(pi.get("classification") or "—"),
                annual_biennial="A",
                max_solids_tons_ac=max_solids,
                max_solids_tons_field=max_solids * acres,
                planned_solids_tons_ac=planned_solids,
                planned_solids_tons_field=planned_solids * acres,
                pct_of_max_solids=(planned_solids / max_solids * 100.0) if max_solids else 0.0,
                max_effluent_rate=max_eff,
                planned_effluent_rate=planned_eff,
                awc=_z(plan.available_water_capacity or plan.water_holding_capacity),
                soil_texture=_z(plan.soil_texture),
            )
        )

    if not field_rows and (plan.lmu_field or plan.pi_lmu or plan.appl_area_acres):
        acres = _num(plan.appl_area_acres)
        field_rows.append(
            WetDryFieldRow(
                field_no=_z(plan.lmu_field or plan.pi_lmu),
                acres=acres,
                crop=_z(plan.crop_name or plan.pi_crop),
                soil_test_p=_z(plan.soil_p or plan.pi_soil_test_p),
                pi_class="—",
                annual_biennial="A",
                max_solids_tons_ac=max_solids,
                max_solids_tons_field=max_solids * acres,
                planned_solids_tons_ac=planned_solids,
                planned_solids_tons_field=planned_solids * acres,
                pct_of_max_solids=(planned_solids / max_solids * 100.0) if max_solids else 0.0,
                max_effluent_rate=max_eff,
                planned_effluent_rate=planned_eff,
                awc=_z(plan.available_water_capacity or plan.water_holding_capacity),
                soil_texture=_z(plan.soil_texture),
            )
        )

    return WetDryPlanDoc(
        county=_z(plan.county),
        farm_name=_z(plan.farm_name),
        permit_number=_z(plan.permit_number),
        planner_name=_z(plan.planner_name),
        plan_year=_z(plan.plan_year),
        animal_count=_z(plan.animal_count),
        animal_weight=_z(plan.animal_weight),
        days_confined=_z(plan.days_confined),
        hours_confined=_z(plan.hours_confined),
        effluent_source=_z(plan.effluent_source),
        solids_source=_z(plan.solids_source),
        effluent_n=_z(plan.effluent_n),
        effluent_p=_z(plan.effluent_p),
        effluent_k=_z(plan.effluent_k),
        solids_n=_z(plan.solids_n),
        solids_p=_z(plan.solids_p),
        solids_k=_z(plan.solids_k),
        solids_moisture=_z(plan.solids_moisture),
        nutrient_effluent_n=eff_n,
        nutrient_effluent_p2o5=eff_p,
        nutrient_effluent_k2o=eff_k,
        nutrient_solids_n=sol_n,
        nutrient_solids_p2o5=sol_p,
        nutrient_solids_k2o=sol_k,
        effluent_acre_feet=_z(plan.effluent_acre_feet),
        effluent_units=_z(plan.effluent_units or plan.effluent_application_unit),
        dry_tons_solids=_z(plan.dry_tons_solids),
        fields=field_rows,
        total_app_acres=area_tot.application_acres if areas else sum(f.acres for f in field_rows),
        total_max_solids_tons=sum(f.max_solids_tons_field for f in field_rows),
        total_planned_solids_tons=sum(f.planned_solids_tons_field for f in field_rows),
        plan_based_on=PLAN_BASED_ON,
        printed_at=_stamp(stamp),
        tmdl=_z(plan.tmdl),
        dead_bird_disposal=_z(plan.dead_bird_disposal),
    )
