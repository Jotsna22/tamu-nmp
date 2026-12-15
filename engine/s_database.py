"""S sheet crop rate reference table.

Crop × P-Index rate grid matches Excel sheet S
(print: s_database_590_Organic_NM_Plan_ver_5_Rev8-1-14.pdf / S_tables.pdf;
headers from labels_S; numeric cache from formulas_S / s_crop_rates.json).

Sheet S also has litter/effluent book-value blocks above the crop grid in Excel;
those are not part of the S Database PDF print and are not shown on this page.
"""

from __future__ import annotations

import json
import math
from dataclasses import dataclass
from functools import lru_cache
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CROP_RATES_PATH = ROOT / "legacy" / "extracted" / "s_crop_rates.json"
MORTALITY_NOTES_PATH = ROOT / "legacy" / "extracted" / "s_mortality_notes.json"

# Excel column order under the crop block (A = crop label).
CROP_VALUE_COLS = list("BCDEFGHIJKLMN")


@dataclass(frozen=True)
class CropRateRow:
    crop: str
    pi_class: str
    label: str
    values: dict[str, str]  # col letter → display string


@dataclass(frozen=True)
class MortalityNote:
    title: str
    text: str
    addr: str


@dataclass(frozen=True)
class SDatabaseView:
    crop_rows: list[CropRateRow]
    crop_names: list[str]
    filter_q: str
    headers: dict[str, str]
    group_headers: dict[str, str]
    notes: list[str]
    mortality_notes: list[MortalityNote]


def _round_half_up(num: float) -> int:
    """Match printed S-sheet integers (Excel/PDF half-up, not banker's round)."""
    return int(math.floor(num + 0.5))


def _excel_cell(value: str | None, *, pi_class: str, col: str) -> str:
    """Match printed S crop-grid conventions (Rev 8-1-14 PDF / Excel sheet S)."""
    if value in (None, ""):
        return ""
    text = str(value).strip()
    if text in {"#DIV/0!", "#VALUE!", "#N/A", "FALSE", "TRUE"}:
        return text
    # Max. Appl. Broiler Cake Only (B–E): VL-L prints FALSE in the S PDF
    # (extract cache stores 0). Both-cake-and-litter J–K stay numeric 0.
    if pi_class == "VL - L" and text in {"0", "0.0"} and col in set("BCDE"):
        return "FALSE"
    # Column N (Solids NMP Max for biennial application): M and VL-L rows
    # are FALSE in Excel/PDF, but formulas_S caches them as 0.
    if col == "N" and text in {"0", "0.0"}:
        return "FALSE"
    try:
        num = float(text)
    except ValueError:
        return text
    # Rate cells print as whole numbers on the S database PDF.
    return str(_round_half_up(num))


@lru_cache(maxsize=1)
def _crop_payload() -> dict:
    if not CROP_RATES_PATH.exists():
        return {"headers": {}, "group_headers": {}, "rows": []}
    return json.loads(CROP_RATES_PATH.read_text())


@lru_cache(maxsize=1)
def _mortality_notes() -> list[MortalityNote]:
    if not MORTALITY_NOTES_PATH.exists():
        return []
    payload = json.loads(MORTALITY_NOTES_PATH.read_text())
    notes: list[MortalityNote] = []
    for item in payload.get("notes") or []:
        text = str(item.get("text") or "").strip()
        if not text:
            continue
        notes.append(
            MortalityNote(
                title=str(item.get("title") or "").strip(),
                text=text,
                addr=str(item.get("addr") or "").strip(),
            )
        )
    return notes


@lru_cache(maxsize=1)
def _all_crop_rows() -> list[CropRateRow]:
    payload = _crop_payload()
    rows: list[CropRateRow] = []
    for item in payload.get("rows") or []:
        pi = str(item.get("pi_class") or "").strip()
        values = {
            col: _excel_cell(item.get(f"col_{col}"), pi_class=pi, col=col)
            for col in CROP_VALUE_COLS
        }
        rows.append(
            CropRateRow(
                crop=str(item.get("crop") or "").strip(),
                pi_class=pi,
                label=str(item.get("label") or "").strip(),
                values=values,
            )
        )
    return rows


def load_s_database(filter_q: str = "") -> SDatabaseView:
    notes: list[str] = [
        "Layout and values follow Excel sheet S / S database PDF (ver 5 Rev 8-1-14).",
        "Orange = solids (cake) · Blue = liquids / both · Yellow = TMDL / biennial.",
        "Liquid cells often show #DIV/0! until litter/manure analysis is filled — same as Excel.",
    ]

    payload = _crop_payload()
    headers = dict(payload.get("headers") or {})
    group_headers = dict(payload.get("group_headers") or {})

    q = (filter_q or "").strip().lower()
    crop_rows = _all_crop_rows()
    if q:
        crop_rows = [
            r
            for r in crop_rows
            if q in r.crop.lower() or q in r.pi_class.lower() or q in r.label.lower()
        ]
    crop_names = sorted({r.crop for r in _all_crop_rows()})

    if not _all_crop_rows():
        notes.append("Crop rate JSON missing — regenerate from formulas_S / S_tables.pdf.")

    return SDatabaseView(
        crop_rows=crop_rows,
        crop_names=crop_names,
        filter_q=filter_q or "",
        headers=headers,
        group_headers=group_headers,
        notes=notes,
        mortality_notes=_mortality_notes(),
    )
