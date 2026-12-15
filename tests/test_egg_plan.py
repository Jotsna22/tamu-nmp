"""EggPlan printed document assembly."""

from datetime import datetime

from engine.egg_plan import build_egg_plan
from engine.models import PlanState


def test_build_egg_plan_empty_defaults():
    doc = build_egg_plan(PlanState(), now=datetime(2026, 11, 9, 22, 5))
    assert doc.county == "0"
    assert doc.animal_count == "0"
    assert doc.fields == []
    assert "590 Organic" in doc.plan_based_on


def test_build_egg_plan_with_afo_and_field():
    plan = PlanState(
        county="Brazos",
        farm_name="Egg Farm",
        plan_year="2026",
        animal_count="120000",
        animal_weight="3.5",
        days_confined="365",
        hours_confined="24",
        effluent_n="0.05",
        effluent_p="0.02",
        effluent_k="0.03",
        solids_n="2.5",
        solids_p="1.2",
        solids_k="1.5",
        solids_moisture="30",
        dry_tons_solids="400",
        effluent_acre_feet="12",
        buffer_rows=[
            {"field_no": "A1", "total_acres": "50", "fs": "5", "fb": "0", "rfb": "0", "olea": "0"},
        ],
        pi_fields=[{"lmu": "A1", "crop": "Coastal", "classification": "Low"}],
        crop_name="Coastal",
        soil_p="80",
        solids_tons_per_acre="2.5",
        effluent_rate="1.5",
        available_water_capacity="3.2",
        soil_texture="clay loam",
    )
    doc = build_egg_plan(plan, now=datetime(2026, 11, 9, 22, 5))
    assert doc.county == "Brazos"
    assert doc.animal_count == "120000"
    assert doc.nutrient_effluent_n > 0
    assert doc.nutrient_solids_n > 0
    assert len(doc.fields) == 1
    assert doc.fields[0].field_no == "A1"
    assert doc.fields[0].acres == 45.0
    assert doc.fields[0].max_solids_tons_ac == 2.5
    assert doc.fields[0].max_effluent_rate == 1.5
    assert doc.fields[0].awc == "3.2"
