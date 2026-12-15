"""NP_CkPlan printed NMP document helpers (Non-Producer Dry Chicken Plan).

Layout follows the Excel NP_CkPlan printout
(legacy/extracted/NP_CkPlan_print.pdf). For landowners receiving poultry litter
when the farm is not a poultry operation (LitterInfo poultry operation = No).
Numeric table engines that still live in CIS / AdjSolids / Tables show 0 until
those sheets are fully ported.
"""

from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime

from engine.birds import calculate_birds
from engine.buffers import BufferError, build_fields, totals
from engine.cover import PLAN_BASED_ON
from engine.manure import moisture_from_dry_matter, solids_nutrients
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
class NPCkFieldRow:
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


@dataclass(frozen=True)
class NP_CkPlanDoc:
    county: str
    farm_name: str
    permit_number: str
    planner_name: str
    litter_source: str
    poultry_operation: str
    litter_n: str
    litter_p: str
    litter_k: str
    litter_dry_matter: str
    litter_moisture: str
    nutrient_n: float
    nutrient_p2o5: float
    nutrient_k2o: float
    houses: str
    house_size: str
    market_weight: str
    weeks: str
    batches: str
    mortality: str
    birds_winter: str
    birds_summer: str
    days_in_houses: float
    avg_birds: float
    max_placed: float
    winter_birds: float
    summer_birds: float
    fields: list[NPCkFieldRow]
    total_app_acres: float
    total_max_tons: float
    total_planned_tons: float
    plan_based_on: str
    printed_at: str
    tmdl: str


def build_np_ck_plan(plan: PlanState, now: datetime | None = None) -> NP_CkPlanDoc:
    stamp = now or datetime.now()
    birds = calculate_birds(plan)

    moisture = "0"
    if plan.litter_dry_matter not in ("", None):
        try:
            moisture = f"{moisture_from_dry_matter(plan.litter_dry_matter):g}"
        except (TypeError, ValueError):
            moisture = "0"

    n_lb = p_lb = k_lb = 0.0
    try:
        load = solids_nutrients(
            plan.litter_n or "0",
            plan.litter_p or "0",
            plan.litter_k or "0",
            moisture if moisture not in ("", "0") else "25",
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
    planned_rate = max_rate  # until AdjSolids planned % is ported

    field_rows: list[NPCkFieldRow] = []
    for area in areas:
        pi = pi_by_lmu.get(area.field_no, {})
        acres = area.application_acres
        max_field = max_rate * acres
        planned_field = planned_rate * acres
        pct = (planned_rate / max_rate * 100.0) if max_rate else 0.0
        field_rows.append(
            NPCkFieldRow(
                field_no=area.field_no or "—",
                acres=acres,
                crop=(plan.crop_name or plan.pi_crop or pi.get("crop") or "—"),
                soil_test_p=_z(plan.soil_p),
                pi_class=str(pi.get("classification") or "—"),
                annual_biennial="A",
                max_tons_ac=max_rate,
                max_tons_field=max_field,
                planned_tons_ac=planned_rate,
                planned_tons_field=planned_field,
                pct_of_max=pct,
            )
        )

    # If no buffers yet, still show a single crop/LMU row from crop entry.
    if not field_rows and (plan.lmu_field or plan.pi_lmu or plan.appl_area_acres):
        acres = _num(plan.appl_area_acres)
        field_rows.append(
            NPCkFieldRow(
                field_no=_z(plan.lmu_field or plan.pi_lmu),
                acres=acres,
                crop=_z(plan.crop_name or plan.pi_crop),
                soil_test_p=_z(plan.soil_p),
                pi_class="—",
                annual_biennial="A",
                max_tons_ac=max_rate,
                max_tons_field=max_rate * acres,
                planned_tons_ac=planned_rate,
                planned_tons_field=planned_rate * acres,
                pct_of_max=(planned_rate / max_rate * 100.0) if max_rate else 0.0,
            )
        )

    days = 0.0
    try:
        days = float(plan.weeks_per_batch) * 7 * float(plan.batches_per_year)
    except (TypeError, ValueError):
        days = 0.0

    return NP_CkPlanDoc(
        county=_z(plan.county),
        farm_name=_z(plan.farm_name),
        permit_number=_z(plan.permit_number),
        planner_name=_z(plan.planner_name),
        litter_source=_z(plan.litter_source),
        poultry_operation=_z(plan.poultry_operation),
        litter_n=_z(plan.litter_n),
        litter_p=_z(plan.litter_p),
        litter_k=_z(plan.litter_k),
        litter_dry_matter=_z(plan.litter_dry_matter),
        litter_moisture=_z(moisture),
        nutrient_n=n_lb,
        nutrient_p2o5=p_lb,
        nutrient_k2o=k_lb,
        houses=_z(plan.house_count),
        house_size=_z(plan.house_size),
        market_weight=_z(plan.market_bird_weight),
        weeks=_z(plan.weeks_per_batch),
        batches=_z(plan.batches_per_year),
        mortality=_z(plan.mortality_pct),
        birds_winter=_z(plan.birds_winter),
        birds_summer=_z(plan.birds_summer),
        days_in_houses=days,
        avg_birds=birds.avg_total_birds,
        max_placed=birds.max_placed_birds,
        winter_birds=birds.winter_birds,
        summer_birds=birds.summer_birds,
        fields=field_rows,
        total_app_acres=area_tot.application_acres if areas else sum(f.acres for f in field_rows),
        total_max_tons=sum(f.max_tons_field for f in field_rows),
        total_planned_tons=sum(f.planned_tons_field for f in field_rows),
        plan_based_on=PLAN_BASED_ON,
        printed_at=_stamp(stamp),
        tmdl=_z(plan.tmdl),
    )
