# Texas A&M 590 Organic Nutrient Management Plan

Web application that modernizes the legacy `590_Organic_NM_Plan_ver_5_Rev8-1-14.xlsm` workbook (NRCS Conservation Practice Standard 590).

The calculation engine is plain Python (`engine/`). The UI is FastAPI (`app/`). They do not import each other the other way around.

## What is already transcribed

- Wizard routing from `GoCmds.bas` (waste type, poultry vs AFO vs biosolids, East/West P Index)
- Phosphorus Index scoring from `EastTX` / `East_PI` (zero-tolerance class thresholds)
- Manure liquid and solids conversions from the `Manure` sheet
- 253-county rainfall lookup that drives East vs West Texas

## Run locally

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python run.py
```

Open http://127.0.0.1:8000

```bash
python -m unittest discover -s tests -v
```

## Layout

| Path | Purpose |
| --- | --- |
| `engine/` | Formulas and routing. No web framework. |
| `app/` | FastAPI + templates |
| `legacy/vba/` | Decompiled macros |
| `legacy/extracted/` | Per-sheet formula dumps |
| `docs/` | Discovery notes and TDD starter |
| `tests/` | Golden-value checks against Excel |

## SDLC next increment

Port `CIS` → `AWC` → `AdjEff` / `AdjSolids` → `Tables` / `ChickenPlan` with golden-file tests against Excel calculated values.
