"""Wizard routing transcribed from legacy/vba/GoCmds.bas.

VBA macros hide/show sheets. Here each macro becomes a named next-step.
Cell references in comments are the Excel originals.
"""

from __future__ import annotations

from engine.lookups import rainfall_for_county
from engine.models import PlanState

# AFOInfo!F14 — composite flag used by go_AFOInfo_Next
AFO_MISSING = 0
AFO_RECEIVING_NO_ANALYSIS = 1
AFO_RECEIVING_WITH_ANALYSIS = 2
AFO_ON_SITE_NOT_FIRST_YEAR = 3
AFO_ON_SITE_FIRST_YEAR = 4  # book values


class RoutingError(ValueError):
    """User-correctable validation error, matching Excel MsgBox text."""


def afo_flag(plan: PlanState) -> int:
    """AFOInfo!F14."""
    receiving = (plan.receiving_waste or "").strip()
    b14 = (plan.first_year_or_analysis or "").strip()
    if receiving == "" or b14 == "":
        return AFO_MISSING
    if receiving == "Yes" and b14 == "No":
        return AFO_RECEIVING_NO_ANALYSIS
    if receiving == "Yes" and b14 == "Yes":
        return AFO_RECEIVING_WITH_ANALYSIS
    if receiving == "No" and b14 == "No":
        return AFO_ON_SITE_NOT_FIRST_YEAR
    return AFO_ON_SITE_FIRST_YEAR


def application_type_effective(plan: PlanState) -> str:
    """AnalysisInfo!F3 — non-producer plans append ' NP'."""
    base = plan.application_type
    if plan.receiving_waste == "Yes" and base:
        if not base.endswith(" NP"):
            return f"{base} NP"
    return base


def pi_region(plan: PlanState) -> str | None:
    """go_PI_Report_EastTXWestTX uses General!H8 (VLOOKUP of county rainfall)."""
    rain = rainfall_for_county(plan.county)
    if rain == ">25.0 inches":
        return "east"
    if rain == "<25.0 inches":
        return "west"
    return None


def next_after_general(plan: PlanState) -> str:
    """go_General_Next — General!B28 is required, then Buffers."""
    if not (plan.waste_type or "").strip():
        raise RoutingError("ERROR - No Entry in Cell B28.  You Must Correct it Now!")
    return "buffers"


def next_after_buffers(plan: PlanState) -> str:
    """go_TypeWaste — branch on General!B28."""
    waste = plan.waste_type
    if waste == "Dry Poultry":
        return "litter"
    if waste == "Biosolids":
        return "bio"
    return "afo"


def next_after_litter(plan: PlanState) -> str:
    """go_LitterInfo_Next — LitterInfo!B13."""
    answer = (plan.poultry_operation or "").strip()
    if answer == "":
        raise RoutingError("ERROR - No Entry in Cell B13.  You Must Correct it Now!")
    if answer == "Yes":
        return "birds"
    # Route to East TX or West TX PI based on county rainfall
    region = pi_region(plan)
    if region == "east":
        return "pi_east"
    return "pi_west"


def next_after_birds(plan: PlanState) -> str:
    """go_BirdInfo_PI — route to correct PI page based on county rainfall."""
    # Route to East TX or West TX PI based on county rainfall
    region = pi_region(plan)
    if region == "east":
        return "pi_east"
    return "pi_west"


def next_after_bio(plan: PlanState) -> str:
    """go_BioInfo_Next — BioInfo!B5 required, then route to correct PI page based on rainfall."""
    if not (plan.biosolid_type or "").strip():
        raise RoutingError("ERROR - No Entry in Cell B5.  You Must Correct it Now!")
    # Route to East TX or West TX PI based on county rainfall
    region = pi_region(plan)
    if region == "east":
        return "pi_east"
    return "pi_west"


def next_after_afo(plan: PlanState) -> str:
    """go_AFOInfo_Next — AFOInfo!F14 must not be 0 or 1."""
    flag = afo_flag(plan)
    if flag == AFO_MISSING:
        raise RoutingError(
            "ERROR - No Entry either in Cell B5 or Cell B14.  You Must Correct it Now!"
        )
    if flag == AFO_RECEIVING_NO_ANALYSIS:
        raise RoutingError(
            "ERROR - You must have a waste analysis.  You must correct it before you can go on!"
        )
    return "analysis"


def next_after_analysis(plan: PlanState) -> str:
    """go_AnalysisInfo_Next — AnalysisInfo!B4 required, then route to correct PI page based on rainfall."""
    if not (plan.application_type or "").strip():
        raise RoutingError("ERROR - No Entry in Cell B4.  You Must Correct it Now!")
    # Route to East TX or West TX PI based on county rainfall
    region = pi_region(plan)
    if region == "east":
        return "pi_east"
    return "pi_west"


def next_step(plan: PlanState, current: str) -> str:
    dispatch = {
        "general": next_after_general,
        "buffers": next_after_buffers,
        "litter": next_after_litter,
        "birds": next_after_birds,
        "bio": next_after_bio,
        "afo": next_after_afo,
        "analysis": next_after_analysis,
        "pi_east": lambda _p: "pi_report",
        "pi_west": lambda _p: "pi_report",
        "pi_report": lambda _p: "crops",
        "runoff": lambda _p: "pi_east",  # or pi_west depending on where user came from
        "crops": lambda _p: "rates",
        "rates": lambda _p: "tables",
    }
    if current not in dispatch:
        raise RoutingError(f"Unknown step: {current}")
    return dispatch[current](plan)


def plan_destination(plan: PlanState) -> str:
    """go_AdjSolids_CNMP / go_Tables_WastePlan — which printed plan sheet Excel would open."""
    waste = plan.waste_type
    if waste == "Egg Operation":
        return "WetPlan"
    if waste == "Dry Poultry":
        if plan.poultry_operation == "Yes":
            return "ChickenPlan"
        if plan.poultry_operation == "No":
            return "NP_CkPlan"
        return "ChickenPlan"
    if waste == "Biosolids":
        return "BiosolidPlan"

    applied = application_type_effective(plan)
    mapping = {
        "Effluent Only": "WetPlan",
        "Solids Only": "DryPlan",
        "Both Effluent and Solids": "WetDryPlan",
        "Effluent Only NP": "NP_EffPlan",
        "Solids Only NP": "NP_SolidsPlan",
        "Both Effluent and Solids NP": "NP_BothPlan",
    }
    return mapping.get(applied, "Tables")
