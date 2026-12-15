"""ChickenPlan printed document assembly."""

from datetime import datetime

from engine.chicken_plan import build_chicken_plan
from engine.models import PlanState


def test_build_chicken_plan_empty_defaults():
    doc = build_chicken_plan(PlanState(), now=datetime(2026, 11, 9, 20, 42))
    assert doc.county == "0"
    assert doc.farm_name == "0"
    assert doc.avg_birds == 0.0
    assert doc.max_placed == 0.0
    assert doc.fields == []
    assert doc.total_app_acres == 0.0
    assert "590 Organic" in doc.plan_based_on
    assert "11/9/26" in doc.printed_at


def test_build_chicken_plan_with_birds_and_field():
    plan = PlanState(
        county="Brazos",
        farm_name="Test Farm",
        poultry_operation="Broilers",
        litter_source="On-farm",
        litter_n="3.5",
        litter_p="1.8",
        litter_k="2.1",
        litter_dry_matter="75",
        house_count="4",
        house_size="40x500",
        market_bird_weight="6.5",
        weeks_per_batch="7",
        batches_per_year="5",
        winter_batches="3",
        summer_batches="2",
        birds_winter="25000",
        birds_summer="22000",
        mortality_pct="4",
        buffer_rows=[
            {"field_no": "1", "total_acres": "40", "fs": "2", "fb": "0", "rfb": "0", "olea": "0"},
        ],
        pi_fields=[{"lmu": "1", "crop": "Coastal Bermudagrass", "classification": "Medium"}],
        crop_name="Coastal Bermudagrass",
        soil_p="45",
        solids_tons_per_acre="3",
    )
    doc = build_chicken_plan(plan, now=datetime(2026, 11, 9, 20, 42))
    assert doc.county == "Brazos"
    assert doc.litter_moisture == "25"
    assert doc.nutrient_n > 0
    assert doc.max_placed == 100000.0  # max(25000,22000) * 4
    assert doc.days_in_houses == 245.0  # 7*7*5
    assert len(doc.fields) == 1
    assert doc.fields[0].field_no == "1"
    assert doc.fields[0].acres == 38.0
    assert doc.fields[0].max_tons_ac == 3.0
    assert doc.fields[0].max_tons_field == 114.0
    assert doc.fields[0].pi_class == "Medium"
