"""Print All Entries for TCEQ — Excel PrintAllEntrySheets / Entries sheet print.

Excel Print_Entries picks one block by plan type:
  Dry Poultry → Entries!A1:C50
  Biosolids   → Entries!A101:C130
  everything else → Entries!A51:C99

Layout is a label | value form under the page header
"Waste Utilization and Nutrient Management Data Entries".
Blank values still print (same as Excel).
"""

from __future__ import annotations

from datetime import datetime
from typing import Any

from engine.buffers import AreaTotals, FieldArea, BufferError, build_fields, totals
from engine.manure import gallons_from_acre_feet
from engine.models import PlanState

PLAN_VERSION = "590 Organic Nutrient Management Plan V 5.0"


def _v(value: Any, default: str = "") -> str:
    text = str(value if value is not None else "").strip()
    return text if text else default


def entries_profile(plan: PlanState) -> str:
    waste = (plan.waste_type or "").strip()
    if waste == "Dry Poultry":
        return "dry_poultry"
    if waste == "Biosolids":
        return "biosolids"
    return "other"


def _row(kind: str, label: str = "", value: str = "", emphasis: str = "") -> dict[str, str]:
    item = {"kind": kind, "label": label, "value": value}
    if emphasis:
        item["emphasis"] = emphasis
    return item


def _estimated_gallons(plan: PlanState) -> str:
    """Entries!B70 — Excel often shows 0 when unset."""
    if plan.effluent_acre_feet in ("", None):
        return "0"
    try:
        return f"{gallons_from_acre_feet(plan.effluent_acre_feet):g}"
    except (TypeError, ValueError):
        return "0"


def _printed_on() -> str:
    now = datetime.now()
    try:
        return now.strftime("%-m/%-d/%y %-I:%M %p")
    except ValueError:
        return now.strftime("%m/%d/%y %I:%M %p")


def _general_block(plan: PlanState) -> list[dict[str, str]]:
    return [
        _row("section", "General Data"),
        _row("field", "Date :", _v(plan.date)),
        _row("field", "Farmer Name :", _v(plan.farm_name)),
        _row("field", "County in which the Land is located :", _v(plan.county)),
        _row("field", "Type of Waste Plan :", _v(plan.waste_type)),
        _row(
            "field",
            "Is this plan in a TMDL watershed for nutrients?                        Yes or No :",
            _v(plan.tmdl),
        ),
        _row(
            "field",
            "Is any field PERMITTED by TCEQ?                                             Yes or No :",
            _v(plan.tceq_permitted),
        ),
        _row("field", "Permit # :", _v(plan.permit_number)),
        _row("note", "All other entries on General Page appear on the Cover Page"),
    ]


def _dry_poultry_block(plan: PlanState) -> list[dict[str, str]]:
    rows = _general_block(plan)
    rows.extend(
        [
            _row("section", "Litter Information"),
            _row("field", "Date of Litter Analysis :", _v(plan.litter_analysis_date)),
            _row("field", "Source of Litter :", _v(plan.litter_source)),
            _row(
                "field",
                "Is this a new oper. with no litter or cake to test? :",
                _v(plan.new_litter_operation),
            ),
            _row("field", "Nitrogen % From Analysis :", _v(plan.litter_n)),
            _row("field", "Phosphorus % From Analysis :", _v(plan.litter_p)),
            _row("field", "Potassium % From Analysis :", _v(plan.litter_k)),
            _row("field", "Dry Matter % From Analysis :", _v(plan.litter_dry_matter)),
            _row("field", "Tons of Litter Used for Feed :", _v(plan.litter_feed_tons)),
            _row(
                "field",
                "Is this Farm a part of a Poultry Operation? :",
                _v(plan.poultry_operation),
            ),
            _row("section", "Cake Information"),
            _row("field", "Date of  CAKE Analysis :", _v(plan.cake_analysis_date)),
            _row("field", "Is Cake being applied to any field? :", _v(plan.cake_applied)),
            _row("field", "Nitrogen % From Analysis :", _v(plan.cake_n)),
            _row("field", "Phosphorus % From Analysis :", _v(plan.cake_p)),
            _row("field", "Potassium % From Analysis :", _v(plan.cake_k)),
            _row("field", "Dry Matter % From Analysis :", _v(plan.cake_dry_matter)),
            _row("field", "Tons of Litter Used for Feed :", _v(plan.cake_feed_tons)),
            _row("section", "Bird Information"),
            _row("field", "Market Bird Weight:", _v(plan.market_bird_weight)),
            _row("field", "Weeks per Batch:", _v(plan.weeks_per_batch)),
            _row("field", "Number Batches per yr.:", _v(plan.batches_per_year)),
            _row("field", "Number Winter Batches:", _v(plan.winter_batches)),
            _row("field", "Number Summer Batches:", _v(plan.summer_batches)),
            _row("field", "Average Mortality %:", _v(plan.mortality_pct)),
            _row("field", "Number of Houses:", _v(plan.house_count)),
            _row("field", "Average Size of Houses:", _v(plan.house_size)),
            _row(
                "field",
                "Number Birds per House per Batch - Winter:",
                _v(plan.birds_winter),
            ),
            _row(
                "field",
                "Number Birds per House per Batch - Summer:",
                _v(plan.birds_summer),
            ),
            _row("field", "Dead Bird Disposal Method:", _v(plan.dead_bird_disposal)),
        ]
    )
    return rows


def _other_block(plan: PlanState) -> list[dict[str, str]]:
    rows = _general_block(plan)
    rows.extend(
        [
            _row("section", "Animal Information"),
            _row("field", "Plan Year :", _v(plan.plan_year)),
            _row(
                "field",
                "Are you receiving waste from another producer? ",
                _v(plan.receiving_waste),
            ),
            _row("field", "Number of animals :", _v(plan.animal_count)),
            _row("field", "Approximate Weight :", _v(plan.animal_weight)),
            _row("field", "Days per year in confinement :", _v(plan.days_confined)),
            _row("field", "Hours per day confined :", _v(plan.hours_confined)),
            _row(
                "field",
                "ACRE FEET of effluent to be irrigated* :",
                _v(plan.effluent_acre_feet),
                emphasis="blue",
            ),
            _row(
                "field",
                "Estimated annual gallons of effluent to be irrigated/applied annually :",
                _estimated_gallons(plan),
            ),
            _row(
                "field",
                "For effluent, do you want application rates shown in gallons or acre inches? :",
                _v(plan.effluent_units),
            ),
            _row(
                "field",
                "Estimated Tons Solids to be Land Applied Annually (on or off site)* :",
                _v(plan.dry_tons_solids),
                emphasis="red",
            ),
            _row(
                "field",
                "Is this the first Year of the AFO-CAFO Operation? :",
                _v(plan.first_year_or_analysis),
            ),
            _row("section", "Analysis Information"),
            _row("section", "Effluent Information"),
            _row("field", "Date of Analysis:", _v(plan.effluent_analysis_date)),
            _row("field", "Manure Source:", _v(plan.effluent_source)),
            _row("field", "Nitrogen % From Analysis:", _v(plan.effluent_n)),
            _row("field", "Phosphorus % From  Analysis:", _v(plan.effluent_p)),
            _row("field", "Potassium % From Analysis:", _v(plan.effluent_k)),
            _row("field", "Moisture % From  Analysis:", _v(plan.effluent_moisture)),
            _row("section", "Manure / Solids Information"),
            _row("field", "Date of Analysis:", _v(plan.solids_analysis_date)),
            _row("field", "Manure Source:", _v(plan.solids_source)),
            _row("field", "Nitrogen % From  Analysis:", _v(plan.solids_n)),
            _row("field", "Phosphorus % From Analysis:", _v(plan.solids_p)),
            _row("field", "Potassium % From  Analysis:", _v(plan.solids_k)),
            _row("field", "Moisture % From  Analysis:", _v(plan.solids_moisture)),
            _row(
                "field",
                "What will be Applied to Fields on this Farm?",
                _v(plan.application_type),
            ),
            _row(
                "field",
                "Is this Farm part of an AFO-CAFO?",
                _v(plan.receiving_waste),
            ),
        ]
    )
    return rows


def _biosolids_block(plan: PlanState) -> list[dict[str, str]]:
    rows = _general_block(plan)
    rows.extend(
        [
            _row("section", "Biosolids Information"),
            _row("field", "Plan Year :", _v(plan.plan_year)),
            _row("field", "Biosolid Type :", _v(plan.biosolid_type)),
            _row("field", "Analysis Date:", _v(plan.biosolid_analysis_date)),
            _row("field", "Nitrogen % From Biosolids Analysis:", _v(plan.biosolid_n)),
            _row("field", "Phosphorus % From Biosolids Analysis:", _v(plan.biosolid_p)),
            _row("field", "Potassium % From Biosolids Analysis:", _v(plan.biosolid_k)),
            _row("field", "Moisture % From Biosolids Analysis:", _v(plan.biosolid_moisture)),
        ]
    )
    return rows


def entries_sheet_rows(plan: PlanState) -> list[dict[str, str]]:
    profile = entries_profile(plan)
    if profile == "dry_poultry":
        return _dry_poultry_block(plan)
    if profile == "biosolids":
        return _biosolids_block(plan)
    return _other_block(plan)


def tceq_packet_context(plan: PlanState) -> dict[str, Any]:
    """Template context for the Excel-like TCEQ Entries printout."""
    try:
        fields: list[FieldArea] = build_fields(plan.buffer_rows)
    except BufferError:
        fields = []
    area: AreaTotals = totals(fields)

    profile = entries_profile(plan)
    rows = entries_sheet_rows(plan)
    has_values = any(r.get("kind") == "field" and r.get("value") for r in rows)

    return {
        "entries_profile": profile,
        "entries_rows": rows,
        "fields": fields,
        "area_totals": area,
        "plan_version": PLAN_VERSION,
        "printed_on": _printed_on(),
        "show_buffers_page": bool(fields),
        "has_any_entries": has_values or bool(fields),
    }
