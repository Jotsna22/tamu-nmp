"""Curve Number / runoff-class lookups from the Excel Runoff sheet.

Tables match USDA-NRCS-TX Runoff worksheet / run off.pdf:
1) Partial Listing of Curve Numbers
2) Runoff Class Based on Field Slope and Runoff Curve Number
"""

from __future__ import annotations

from typing import Any

# Canonical cover-type keys used in the worksheet.
CURVE_NUMBERS: dict[str, dict[str, dict[str, int]]] = {
    "Pasture": {
        "poor": {"A": 68, "B": 79, "C": 86, "D": 89},
        "fair": {"A": 49, "B": 69, "C": 79, "D": 84},
        "good": {"A": 39, "B": 61, "C": 74, "D": 80},
    },
    "3/ Hayland not grazed": {
        "poor": {"A": 30, "B": 58, "C": 71, "D": 78},
        "fair": {"A": 30, "B": 58, "C": 71, "D": 78},
        "good": {"A": 30, "B": 58, "C": 71, "D": 78},
    },
    "Fallow - bare soil": {
        "poor": {"A": 77, "B": 86, "C": 91, "D": 94},
        "fair": {"A": 77, "B": 86, "C": 91, "D": 94},
        "good": {"A": 77, "B": 86, "C": 91, "D": 94},
    },
    "Fallow w/crop residue (CR)": {
        "poor": {"A": 76, "B": 85, "C": 90, "D": 93},
        "good": {"A": 74, "B": 83, "C": 88, "D": 90},
    },
    "Row Crop - Straight Row": {
        "poor": {"A": 72, "B": 81, "C": 88, "D": 91},
        "good": {"A": 67, "B": 78, "C": 85, "D": 89},
    },
    "Row Crop - Straight Row + CR": {
        "poor": {"A": 71, "B": 80, "C": 87, "D": 90},
        "good": {"A": 64, "B": 75, "C": 82, "D": 85},
    },
    "Row crops contoured & terraced": {
        "poor": {"A": 66, "B": 74, "C": 80, "D": 82},
        "good": {"A": 62, "B": 71, "C": 78, "D": 81},
    },
    "Small grain - Straight Row": {
        "poor": {"A": 65, "B": 76, "C": 84, "D": 88},
        "good": {"A": 63, "B": 75, "C": 83, "D": 87},
    },
    "Small grain - Straight Row + CR": {
        "poor": {"A": 64, "B": 75, "C": 83, "D": 86},
        "good": {"A": 60, "B": 72, "C": 80, "D": 84},
    },
    "Small grain - Contoured and terraced": {
        "poor": {"A": 61, "B": 72, "C": 79, "D": 82},
        "good": {"A": 59, "B": 70, "C": 78, "D": 81},
    },
    "Drilled or broadcast legumes, rotational meadow - contoured & terraced": {
        "poor": {"A": 63, "B": 73, "C": 80, "D": 83},
        "good": {"A": 51, "B": 67, "C": 76, "D": 80},
    },
}

# Older form values → canonical cover keys.
COVER_ALIASES = {
    "Hayfield not grazed": "3/ Hayland not grazed",
    "Drilled or broadcast legumes": (
        "Drilled or broadcast legumes, rotational meadow - contoured & terraced"
    ),
}

# Display rows for the CN worksheet (cover may span multiple condition rows).
CURVE_TABLE_ROWS: list[dict[str, Any]] = [
    {"cover": "Pasture", "condition": "poor", "cells": {"A": 68, "B": 79, "C": 86, "D": 89}},
    {"cover": "Pasture", "condition": "fair", "cells": {"A": 49, "B": 69, "C": 79, "D": 84}, "continue": True},
    {"cover": "Pasture", "condition": "good", "cells": {"A": 39, "B": 61, "C": 74, "D": 80}, "continue": True},
    {"cover": "3/ Hayland not grazed", "condition": "", "cells": {"A": 30, "B": 58, "C": 71, "D": 78}},
    {"cover": "Fallow - bare soil", "condition": "", "cells": {"A": 77, "B": 86, "C": 91, "D": 94}},
    {"cover": "Fallow w/crop residue (CR)", "condition": "poor", "cells": {"A": 76, "B": 85, "C": 90, "D": 93}},
    {"cover": "Fallow w/crop residue (CR)", "condition": "good", "cells": {"A": 74, "B": 83, "C": 88, "D": 90}, "continue": True},
    {"cover": "Row Crop - Straight Row", "condition": "poor", "cells": {"A": 72, "B": 81, "C": 88, "D": 91}},
    {"cover": "Row Crop - Straight Row", "condition": "good", "cells": {"A": 67, "B": 78, "C": 85, "D": 89}, "continue": True},
    {"cover": "Row Crop - Straight Row + CR", "condition": "poor", "cells": {"A": 71, "B": 80, "C": 87, "D": 90}},
    {"cover": "Row Crop - Straight Row + CR", "condition": "good", "cells": {"A": 64, "B": 75, "C": 82, "D": 85}, "continue": True},
    {"cover": "Row crops contoured & terraced", "condition": "poor", "cells": {"A": 66, "B": 74, "C": 80, "D": 82}},
    {"cover": "Row crops contoured & terraced", "condition": "good", "cells": {"A": 62, "B": 71, "C": 78, "D": 81}, "continue": True},
    {"cover": "Small grain - Straight Row", "condition": "poor", "cells": {"A": 65, "B": 76, "C": 84, "D": 88}},
    {"cover": "Small grain - Straight Row", "condition": "good", "cells": {"A": 63, "B": 75, "C": 83, "D": 87}, "continue": True},
    {"cover": "Small grain - Straight Row + CR", "condition": "poor", "cells": {"A": 64, "B": 75, "C": 83, "D": 86}},
    {"cover": "Small grain - Straight Row + CR", "condition": "good", "cells": {"A": 60, "B": 72, "C": 80, "D": 84}, "continue": True},
    {"cover": "Small grain - Contoured and terraced", "condition": "poor", "cells": {"A": 61, "B": 72, "C": 79, "D": 82}},
    {"cover": "Small grain - Contoured and terraced", "condition": "good", "cells": {"A": 59, "B": 70, "C": 78, "D": 81}, "continue": True},
    {
        "cover": "Drilled or broadcast legumes, rotational meadow - contoured & terraced",
        "condition": "poor",
        "cells": {"A": 63, "B": 73, "C": 80, "D": 83},
    },
    {
        "cover": "Drilled or broadcast legumes, rotational meadow - contoured & terraced",
        "condition": "good",
        "cells": {"A": 51, "B": 67, "C": 76, "D": 80},
        "continue": True,
    },
]

# CN column headers in the second table (Excel / PDF).
CN_RANGE_HEADERS = ("<50", "50 to 60", ">60 - 70", ">70 to 80", "> 80")
CN_RANGE_KEYS = ("<50", "50-60", "60-70", "70-80", ">80")

# Slope rows × CN-range columns — from Excel Runoff!B31:F36 / PDF page 1.
RUNOFF_CLASS_TABLE: list[dict[str, Any]] = [
    {"slope": "< 1", "slope_key": "<1", "codes": ("N", "N", "N", "N", "M")},
    {"slope": "1 to 2", "slope_key": "1-2", "codes": ("N", "N", "VL", "L", "M")},
    {"slope": "> 2 to 4", "slope_key": "2-4", "codes": ("N", "N", "L", "M", "H")},
    {"slope": "> 4 to 8", "slope_key": "4-8", "codes": ("N", "VL", "M", "H", "VH")},
    {"slope": "> 8 to 16", "slope_key": "8-16", "codes": ("VL", "L", "M", "VH", "VH")},
    {"slope": "> 16", "slope_key": ">16", "codes": ("VL", "L", "H", "VH", "VH")},
]

# Keyed lookup used by get_runoff_class (same matrix as RUNOFF_CLASS_TABLE).
RUNOFF_CLASS = {
    "<50": {"<1": "N", "1-2": "N", "2-4": "N", "4-8": "N", "8-16": "VL", ">16": "VL"},
    "50-60": {"<1": "N", "1-2": "N", "2-4": "N", "4-8": "VL", "8-16": "L", ">16": "L"},
    "60-70": {"<1": "N", "1-2": "VL", "2-4": "L", "4-8": "M", "8-16": "M", ">16": "H"},
    "70-80": {"<1": "N", "1-2": "L", "2-4": "M", "4-8": "H", "8-16": "VH", ">16": "VH"},
    ">80": {"<1": "M", "1-2": "M", "2-4": "H", "4-8": "VH", "8-16": "VH", ">16": "VH"},
}

LEGEND = (
    ("N", "Negligible"),
    ("VL", "Very Low"),
    ("L", "Low"),
    ("M", "Moderate"),
    ("H", "High"),
    ("VH", "Very High"),
)


def normalize_cover_type(cover_type: str) -> str:
    cover = (cover_type or "").strip()
    return COVER_ALIASES.get(cover, cover)


def cn_range_key(curve_number: int) -> str:
    if curve_number < 50:
        return "<50"
    if curve_number <= 60:
        return "50-60"
    if curve_number <= 70:
        return "60-70"
    if curve_number <= 80:
        return "70-80"
    return ">80"


def get_curve_number(cover_type: str, hydrologic_condition: str, soil_group: str) -> int | None:
    """Look up curve number from cover type, hydrologic condition, and soil group."""
    cover = normalize_cover_type(cover_type)
    condition = (hydrologic_condition or "").strip().lower()
    group = (soil_group or "").strip().upper()
    if not cover or not group:
        return None

    conditions = CURVE_NUMBERS.get(cover)
    if not conditions:
        return None

    if condition not in conditions:
        # Excel leaves Hydrologic Condition blank for some covers; values are identical.
        identical = len({tuple(sorted(vals.items())) for vals in conditions.values()}) == 1
        if identical or not condition:
            condition = "poor" if "poor" in conditions else next(iter(conditions))
        else:
            return None

    return conditions[condition].get(group)


def get_runoff_class(curve_number: int | None, field_slope: str | None) -> str | None:
    """Look up runoff class from curve number and field slope key."""
    if curve_number is None or not field_slope:
        return None
    slope = field_slope.strip()
    return RUNOFF_CLASS[cn_range_key(int(curve_number))].get(slope)


def runoff_page_context() -> dict[str, Any]:
    """Template data for the worksheet-style Runoff page."""
    rows: list[dict[str, Any]] = []
    counts: dict[str, int] = {}
    for row in CURVE_TABLE_ROWS:
        counts[row["cover"]] = counts.get(row["cover"], 0) + 1
    seen: set[str] = set()
    for row in CURVE_TABLE_ROWS:
        item = dict(row)
        if row["cover"] not in seen:
            item["rowspan"] = counts[row["cover"]]
            item["show_cover"] = True
            seen.add(row["cover"])
        else:
            item["show_cover"] = False
        rows.append(item)
    return {
        "curve_table_rows": rows,
        "cn_range_headers": CN_RANGE_HEADERS,
        "cn_range_keys": CN_RANGE_KEYS,
        "runoff_class_table": RUNOFF_CLASS_TABLE,
        "runoff_legend": LEGEND,
        "soil_groups": ("A", "B", "C", "D"),
    }
