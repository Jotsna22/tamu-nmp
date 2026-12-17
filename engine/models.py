from __future__ import annotations

from dataclasses import dataclass, field, asdict
from typing import Any


@dataclass
class PlanState:
    """In-memory nutrient management plan. Field names follow Excel cells where useful."""

    # General!B*
    date: str = ""
    farm_name: str = ""
    farm_address: str = ""
    farm_city_state: str = ""
    farm_phone: str = ""
    owner: str = ""
    owner_address: str = ""
    owner_address2: str = ""
    owner_phone: str = ""
    operator: str = ""
    operator_address: str = ""
    operator_address2: str = ""
    operator_phone: str = ""
    planner_name: str = ""
    planner_position: str = ""
    certificate_number: str = ""
    expiration_date: str = ""
    employer: str = ""
    planner_mailing: str = ""
    planner_city: str = ""
    planner_phone: str = ""
    county: str = ""
    waste_type: str = ""  # General!B28
    tmdl: str = ""
    tceq_permitted: str = ""
    permit_number: str = ""

    # Buffers!7:87 — one dict per field row
    buffer_rows: list[dict[str, Any]] = field(default_factory=list)

    # ActualAppl — document actual application vs planned (per field)
    actual_appl_rows: list[dict[str, Any]] = field(default_factory=list)

    # LitterInfo
    litter_analysis_date: str = ""
    litter_source: str = ""
    new_litter_operation: str = ""
    litter_n: str = ""
    litter_p: str = ""
    litter_k: str = ""
    litter_dry_matter: str = ""
    litter_feed_tons: str = ""
    poultry_operation: str = ""  # LitterInfo!B13
    cake_applied: str = ""
    cake_analysis_date: str = ""
    cake_n: str = ""
    cake_p: str = ""
    cake_k: str = ""
    cake_dry_matter: str = ""
    cake_feed_tons: str = ""

    # BirdInfo
    market_bird_weight: str = ""
    weeks_per_batch: str = ""
    batches_per_year: str = ""
    winter_batches: str = ""
    summer_batches: str = ""
    mortality_pct: str = ""
    house_count: str = ""
    house_size: str = ""
    birds_winter: str = ""
    birds_summer: str = ""
    dead_bird_disposal: str = ""

    # BioInfo
    plan_year: str = ""
    biosolid_type: str = ""
    biosolid_analysis_date: str = ""
    biosolid_n: str = ""
    biosolid_p: str = ""
    biosolid_k: str = ""
    biosolid_moisture: str = ""
    biosolid_other: str = ""
    site_generates_biosolids: str = ""
    biosolid_dry_tons: str = ""

    # AFOInfo
    receiving_waste: str = ""  # AFOInfo!B5
    animal_count: str = ""
    animal_weight: str = ""
    days_confined: str = ""
    hours_confined: str = ""
    effluent_acre_feet: str = ""
    effluent_units: str = ""  # gallons | acre inches
    dry_tons_solids: str = ""
    first_year_or_analysis: str = ""  # AFOInfo!B14

    # AnalysisInfo
    application_type: str = ""  # AnalysisInfo!B4
    effluent_analysis_date: str = ""
    effluent_source: str = ""
    effluent_n: str = ""
    effluent_p: str = ""
    effluent_k: str = ""
    effluent_moisture: str = ""
    effluent_other: str = ""
    solids_analysis_date: str = ""
    solids_source: str = ""
    solids_n: str = ""
    solids_p: str = ""
    solids_k: str = ""
    solids_moisture: str = ""
    solids_other: str = ""

    # Phosphorus Index — one field at a time (Excel posts rows to PI_Report)
    pi_fields: list[dict[str, Any]] = field(default_factory=list)
    pi_crop: str = ""
    pi_lmu: str = ""
    pi_slope: str = ""
    pi_curve_number: str = ""
    pi_impaired: str = ""  # Y or N — Impaired Watershed
    pi_soil_test_date: str = ""
    pi_soil_test_p: str = ""
    pi_edit_index: str = ""  # when set, next post replaces this pi_fields index
    pi_inorganic_rate: str = ""
    pi_organic_rate: str = ""
    pi_inorganic_method: str = ""
    pi_organic_method: str = ""
    pi_proximity: str = ""
    pi_runoff: str = ""
    pi_erosion: str = ""

    # Runoff Calculation
    cover_type: str = ""
    hydrologic_condition: str = ""
    soil_group: str = ""
    curve_number: str = ""
    field_slope: str = ""
    runoff_class: str = ""

    # Crop Information (after PI Report)
    soil_n: str = ""
    soil_p: str = ""
    soil_k: str = ""
    lime: str = ""
    lmu_field: str = ""
    crop_name: str = ""
    appl_area_acres: str = ""
    waste_use: str = ""
    plant_analysis: str = ""
    percent_n: str = ""
    percent_p: str = ""
    percent_k: str = ""
    yield_value: str = ""
    yield_unit: str = ""
    p_runoff_potential: str = ""
    rainfall_class: str = ""
    runoff_potential: str = ""
    dry_poultry_type: str = ""  # Cake, Litter, or Both
    effluent_solids_type: str = ""  # E or S

    # AWC (Available Water Capacity)
    soil_series: str = ""
    soil_texture: str = ""
    slope_percent: str = ""
    available_water_capacity: str = ""
    rooting_depth: str = ""
    soil_map_unit: str = ""
    water_holding_capacity: str = ""
    drainage_class: str = ""
    infiltration_rate: str = ""
    awc_notes: str = ""

    # Adjustment - Solids
    solids_rate: str = ""
    solids_application_type: str = ""
    solids_tons_per_acre: str = ""
    solids_notes: str = ""

    # Adjustment - Effluent
    effluent_rate: str = ""
    effluent_application_unit: str = ""
    effluent_application_type: str = ""
    effluent_planned_amount: str = ""
    effluent_notes: str = ""

    errors: list[str] = field(default_factory=list)

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> "PlanState":
        known = {f.name for f in cls.__dataclass_fields__.values()}  # type: ignore[attr-defined]
        return cls(**{k: v for k, v in data.items() if k in known})
