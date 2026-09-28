from __future__ import annotations

import json
from functools import lru_cache
from pathlib import Path

DATA_DIR = Path(__file__).parent / "data"

WASTE_TYPES = (
    "Dry Poultry",
    "Biosolids",
    "Egg Operation",
    "Other AFO-CAFO Waste Plan",
)

APPLICATION_TYPES = (
    "Solids Only",
    "Effluent Only",
    "Both Effluent and Solids",
)

LITTER_SOURCES = (
    "Breeder",
    "Broiler",
    "Brooder Turkey",
    "Light Breeder",
    "Heavy Broiler",
    "Heavy Turkey",
    "Laying Hen",
    "Light Turkey",
    "Med. Turkey",
    "Pullet",
    "Roaster",
)

EFFLUENT_SOURCES = (
    "Beef Feedlot Waste Storage Pond",
    "Dairy Lagoon",
    "Dairy Lagoon Sludge Liquid",
    "Dairy Storage Pond (Agitated)",
    "Dairy Storage Pond (Not Agitated)",
    "Layer Lagoon",
    "Layer Lagoon Sludge Liquid",
    "Layer Storage Pond (Agitated)",
    "Layer Undercage Scraped",
    "Swine (Slats)",
    "Swine Lagoon",
    "Swine Lagoon Sludge Liquid",
    "Swine Storage Pond (Agitated)",
    "Other Effluent",
)

SOLID_SOURCES = (
    "Beef Feedlot Solids",
    "Dairy Lagoon Sludge Solid",
    "Dairy Solids",
    "Layer Lagoon Sludge Solid",
    "Layer Solids",
    "Swine Lagoon Sludge Solid",
    "Swine Solids",
    "Other Solids",
)

BIOSOLID_TYPES = (
    "Lime Stablilized",  # Excel BioInfo!F3 spelling
    "Other",
)

DEAD_BIRD_DISPOSAL = (
    "Incinerator",
    "Freezers",
    "Composter",
    "Rendering",
    "Gators",
)


@lru_cache(maxsize=1)
def counties() -> list[dict]:
    path = DATA_DIR / "counties.json"
    return json.loads(path.read_text(encoding="utf-8"))


def county_names() -> list[str]:
    return [row["county"] for row in counties()]


def rainfall_for_county(county: str) -> str | None:
    for row in counties():
        if row["county"] == county:
            return row["rainfall"]
    return None


def region_for_county(county: str) -> str | None:
    for row in counties():
        if row["county"] == county:
            return row["region"]
    return None
