"""Application Areas, from the Buffers sheet (titled "Application Areas" in A2).

Per field row, Buffers!7:87:

    G = IF(B="","",SUM(C:F))     total buffer acres
    H = IF(B="","",B-G)          actual application acres

Buffer columns are the conservation practices excluded from application:

    FS   393 Filter Strip
    FB   386 Field Border      (acres here, linear feet on the CPO)
    RFB  391 Riparian Forest Buffer
    OLEA Other Land Exclusion Areas (headquarters, frequently flooded areas,
         wooded areas, water bodies)

Column I is asked only when General!H8 is "<25.0 inches" (West Texas):
Buffers!I6 = IF($L$6=">25.0 inches","This Column Intentionally Left Blank", <question>)
"""

from __future__ import annotations

from dataclasses import dataclass

MAX_FIELDS = 81  # Buffers!7:87

BUFFER_PRACTICES = (
    ("fs", "FS", "393 Filter Strip"),
    ("fb", "FB", "386 Field Border"),
    ("rfb", "RFB", "391 Riparian Forest Buffer"),
    ("olea", "OLEA", "Other Land Exclusion Areas"),
)


class BufferError(ValueError):
    """User-correctable entry error."""


@dataclass(frozen=True)
class FieldArea:
    field_no: str
    total_acres: float
    fs: float
    fb: float
    rfb: float
    olea: float
    near_stream: str = ""

    @property
    def total_buffer_acres(self) -> float:
        """Buffers!G = SUM(C:F)."""
        return self.fs + self.fb + self.rfb + self.olea

    @property
    def application_acres(self) -> float:
        """Buffers!H = B - G."""
        return self.total_acres - self.total_buffer_acres


def _acres(value, label: str) -> float:
    """Blank counts as zero; Excel leaves unused buffer columns empty."""
    if value in ("", None):
        return 0.0
    try:
        acres = float(value)
    except (TypeError, ValueError):
        raise BufferError(f"{label} must be a number.") from None
    if acres < 0:
        raise BufferError(f"{label} cannot be negative.")
    return acres


def build_field(row: dict, index: int) -> FieldArea:
    """One Buffers row. Raises BufferError the way Excel's checks would."""
    label = row.get("field_no") or f"row {index + 1}"
    total = _acres(row.get("total_acres"), f"Total acres for {label}")
    if total <= 0:
        raise BufferError(f"Total LMU or field acres are required for {label}.")
    area = FieldArea(
        field_no=str(row.get("field_no") or "").strip(),
        total_acres=total,
        fs=_acres(row.get("fs"), f"FS for {label}"),
        fb=_acres(row.get("fb"), f"FB for {label}"),
        rfb=_acres(row.get("rfb"), f"RFB for {label}"),
        olea=_acres(row.get("olea"), f"OLEA for {label}"),
        near_stream=str(row.get("near_stream") or "").strip(),
    )
    if area.total_buffer_acres > total:
        raise BufferError(
            f"Buffer acres for {label} ({area.total_buffer_acres:g}) "
            f"exceed the total field acres ({total:g})."
        )
    return area


def build_fields(rows: list[dict]) -> list[FieldArea]:
    """Skip rows with nothing entered, matching Excel's IF(B="","") guard."""
    fields: list[FieldArea] = []
    for index, row in enumerate(rows):
        if not any(str(row.get(key) or "").strip() for key in
                   ("field_no", "total_acres", "fs", "fb", "rfb", "olea")):
            continue
        fields.append(build_field(row, index))
    if len(fields) > MAX_FIELDS:
        raise BufferError(f"The Buffers sheet holds {MAX_FIELDS} fields.")
    return fields


@dataclass(frozen=True)
class AreaTotals:
    field_count: int
    total_acres: float
    total_buffer_acres: float
    application_acres: float


def totals(fields: list[FieldArea]) -> AreaTotals:
    return AreaTotals(
        field_count=len(fields),
        total_acres=sum(f.total_acres for f in fields),
        total_buffer_acres=sum(f.total_buffer_acres for f in fields),
        application_acres=sum(f.application_acres for f in fields),
    )


def asks_stream_question(rainfall: str | None) -> bool:
    """Buffers!I6 — the stream question is West Texas only."""
    return rainfall == "<25.0 inches"
