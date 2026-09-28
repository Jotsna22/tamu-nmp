# Technical Design Document (starter)

## 1. Purpose

Replace `590_Organic_NM_Plan_ver_5_Rev8-1-14.xlsm` with a verified web application that produces the same numeric results as the workbook for NRCS 590 Organic Nutrient Management Plans in Texas.

## 2. Architecture

```
┌─────────────┐     ┌──────────────────┐     ┌─────────────────────┐
│  FastAPI UI │────▶│  engine/ (pure)  │────▶│  golden tests vs    │
│  app/       │     │  routing, PI,    │     │  Excel calculated    │
│             │     │  manure, later   │     │  values             │
└─────────────┘     │  CIS/Adj/Tables  │     └─────────────────────┘
                    └──────────────────┘
```

Rules:

- UI never contains a formula.
- Every transcribed formula cites the Excel address in a docstring or comment.
- Tests compare Python output to Excel, not to a rewritten agronomic interpretation.

## 3. Current modules

| Module | Excel source | Status |
| --- | --- | --- |
| `engine.routing` | GoCmds.bas | Implemented + tests |
| `engine.phosphorus_index` | EastTX, East_PI | Implemented + tests |
| `engine.manure` | Manure!F9:F52, AFOInfo!B11 | Implemented + tests |
| `engine.lookups` | General!F:G counties | Implemented (253 counties from the workbook) |
| CIS / AWC / Adj* / Tables / ChickenPlan | formula JSON in `legacy/extracted/` | Not yet ported |

## 4. Data stores

Phase 1 uses an in-memory plan keyed by a cookie (`app.main.PLANS`). Production needs authenticated persistence (Postgres) and export to PDF matching PrintCmds layouts.

Do not store secrets in the repo. Session signing keys come from the environment.

## 5. Verification strategy

1. Extract formulas (`scripts/extract_workbook.py`).
2. Port one sheet family with named functions.
3. Drive the .xlsm with known inputs (LibreOffice/Excel) and save calculated values as `tests/golden/*.json`.
4. Assert Python matches to the last displayed decimal (workbook uses `PrecisionAsDisplayed = False`, so compare full IEEE values then document ROUND/CEILING).

Fixes log (Excel serial dates ~2014) repeatedly changes rounding on effluent Table 4 and >499 ppm P rates. Golden files must come from **this** Rev 8-1-14 file, not an older 590-633 workbook.

## 6. Security (first pass)

- No eval of Excel formulas at runtime.
- Uploaded S_Crops / soil tests are data, never executed.
- Sheet-protection passwords in VBA are obsolete; do not reuse them as app secrets.
- Planner PII (names, phones, permit numbers) is in-scope for FERPA/PII handling once persistence is added.

## 7. Deployment (later)

FastAPI behind uvicorn/gunicorn. AgriLife hosting TBD. This TDD will gain a Deployment Guide section when the engine covers Tables output.
