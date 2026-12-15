"""Printed CNMP plan sheets opened from Welcome Shortcuts.

Excel DryPlan / WetPlan / ChickenPlan / BiosolidPlan / NP_* are mostly print
layouts that pull from General, operation sheets, and Tables. Until Tables is
fully ported, these web pages assemble the plan data already captured in the
wizard into a printable document for each destination sheet.
"""

from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime

from engine.buffers import BufferError, build_fields, totals
from engine.cover import PLAN_BASED_ON, build_cover
from engine.models import PlanState
from engine.routing import plan_destination

PRINTED_PLANS: dict[str, dict[str, str]] = {
    "chicken-plan": {
        "excel": "ChickenPlan",
        "title": "Dry Chicken Plan",
        "audience": "Dry Poultry producers who raise birds on-site (LitterInfo poultry operation = Yes).",
    },
    "egg-plan": {
        "excel": "EggPlan",
        "title": "Egg Operation Chicken Plan",
        "audience": "Egg operations using the AFO / Analysis path.",
    },
    "dry-plan": {
        "excel": "DryPlan",
        "title": "Solids Plan",
        "audience": "AFO-CAFO operations applying solids only.",
    },
    "wet-plan": {
        "excel": "WetPlan",
        "title": "Effluent Plan",
        "audience": "AFO-CAFO / egg operations applying effluent only.",
    },
    "wet-dry-plan": {
        "excel": "WetDryPlan",
        "title": "Solids and Effluent Plan",
        "audience": "AFO-CAFO operations applying both effluent and solids.",
    },
    "biosolid-plan": {
        "excel": "BiosolidPlan",
        "title": "Bio-Solid Plan",
        "audience": "Biosolids nutrient management plans.",
    },
    "np-solids": {
        "excel": "NP_SolidsPlan",
        "title": "Non-Producer Solids Plan",
        "audience": "Landowners importing solids from another producer.",
    },
    "np-eff": {
        "excel": "NP_EffPlan",
        "title": "Non-Producer Effluent Plan",
        "audience": "Landowners importing effluent from another producer.",
    },
    "np-both": {
        "excel": "NP_BothPlan",
        "title": "Non-Producer Both Effluent & Solids Plan",
        "audience": "Landowners importing both effluent and solids.",
    },
    "np-chicken": {
        "excel": "NP_CkPlan",
        "title": "Non-Producer Dry Chicken Plan",
        "audience": "Dry Poultry litter/cake received when the farm is not a poultry operation.",
    },
}


@dataclass(frozen=True)
class PrintedPlanView:
    slug: str
    excel: str
    title: str
    audience: str
    is_active_destination: bool
    destination_code: str
    farm_label: str
    nup_note: str
    cover: object
    fields: list
    area_totals: object | None
    pi_fields: list
    operation_lines: list[tuple[str, str]]
    rate_lines: list[tuple[str, str]]
    printed_at: str
    plan_based_on: str


def _stamp(now: datetime) -> str:
    hour = now.strftime("%I").lstrip("0") or "0"
    return f"{now.month}/{now.day}/{now.strftime('%y')} {hour}:{now.strftime('%M %p')}"


def _operation_lines(plan: PlanState) -> list[tuple[str, str]]:
    lines: list[tuple[str, str]] = []
    waste = plan.waste_type or ""
    if waste == "Dry Poultry":
        lines.extend(
            [
                ("Litter source", plan.litter_source or "—"),
                ("Poultry operation", plan.poultry_operation or "—"),
                ("Litter N / P / K %", f"{plan.litter_n or '—'} / {plan.litter_p or '—'} / {plan.litter_k or '—'}"),
                ("Dry matter %", plan.litter_dry_matter or "—"),
                ("Market bird weight", plan.market_bird_weight or "—"),
                ("Houses", plan.house_count or "—"),
                ("Dead bird disposal", plan.dead_bird_disposal or "—"),
            ]
        )
    elif waste == "Biosolids":
        lines.extend(
            [
                ("Biosolid type", plan.biosolid_type or "—"),
                ("N / P / K %", f"{plan.biosolid_n or '—'} / {plan.biosolid_p or '—'} / {plan.biosolid_k or '—'}"),
                ("Moisture %", plan.biosolid_moisture or "—"),
                ("Site generates biosolids", plan.site_generates_biosolids or "—"),
            ]
        )
    else:
        lines.extend(
            [
                ("Receiving waste", plan.receiving_waste or "—"),
                ("Application type", plan.application_type or "—"),
                ("Animals", plan.animal_count or "—"),
                ("Avg weight", plan.animal_weight or "—"),
                ("Effluent acre-feet", plan.effluent_acre_feet or "—"),
                ("Dry tons solids", plan.dry_tons_solids or "—"),
                ("Effluent N / P / K %", f"{plan.effluent_n or '—'} / {plan.effluent_p or '—'} / {plan.effluent_k or '—'}"),
                ("Solids N / P / K %", f"{plan.solids_n or '—'} / {plan.solids_p or '—'} / {plan.solids_k or '—'}"),
            ]
        )
    return [(label, value if str(value).strip() else "—") for label, value in lines]


def _rate_lines(plan: PlanState) -> list[tuple[str, str]]:
    return [
        ("Crop / LMU", f"{plan.crop_name or plan.pi_crop or '—'} / {plan.lmu_field or plan.pi_lmu or '—'}"),
        ("Application acres (crop entry)", plan.appl_area_acres or "—"),
        ("Solids planned rate", plan.solids_tons_per_acre or plan.solids_rate or "—"),
        ("Effluent planned amount", plan.effluent_planned_amount or plan.effluent_rate or "—"),
        ("Yield goal", f"{plan.yield_value or '—'} {plan.yield_unit or ''}".strip()),
    ]


def build_printed_plan(plan: PlanState, slug: str, now: datetime | None = None) -> PrintedPlanView:
    meta = PRINTED_PLANS[slug]
    stamp = now or datetime.now()
    dest = plan_destination(plan) if plan.waste_type else ""
    try:
        fields = build_fields(plan.buffer_rows)
        area = totals(fields)
    except BufferError:
        fields = []
        area = None

    farm = (plan.permit_number or plan.farm_name or "—").strip() or "—"
    nup = ""
    if (plan.tmdl or "").strip() == "Yes":
        nup = "This Nutrient Management Plan has fields that meet NUPs requirements."

    return PrintedPlanView(
        slug=slug,
        excel=meta["excel"],
        title=meta["title"],
        audience=meta["audience"],
        is_active_destination=dest == meta["excel"],
        destination_code=dest or "—",
        farm_label=farm,
        nup_note=nup,
        cover=build_cover(plan, now=stamp),
        fields=fields,
        area_totals=area,
        pi_fields=list(plan.pi_fields or []),
        operation_lines=_operation_lines(plan),
        rate_lines=_rate_lines(plan),
        printed_at=_stamp(stamp),
        plan_based_on=PLAN_BASED_ON,
    )
