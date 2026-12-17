from __future__ import annotations

import json
import uuid
from datetime import date
from pathlib import Path
from typing import Any

from fastapi import FastAPI, Form, HTTPException, Request
from fastapi.responses import JSONResponse, RedirectResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from jinja2 import Environment, FileSystemLoader

from engine.actual_appl import build_view, seed_rows
from engine.birds import calculate_birds
from engine.buffers import BufferError, asks_stream_question, build_fields, totals
from engine.chicken_plan import build_chicken_plan
from engine.cover import build_cover
from engine.biosolid_plan import build_biosolid_plan
from engine.dry_plan import build_dry_plan
from engine.egg_plan import build_egg_plan
from engine.np_both_plan import build_np_both_plan
from engine.np_ck_plan import build_np_ck_plan
from engine.np_eff_plan import build_np_eff_plan
from engine.np_solids_plan import build_np_solids_plan
from engine.printed_plans import PRINTED_PLANS, build_printed_plan
from engine.wet_dry_plan import build_wet_dry_plan
from engine.wet_plan import build_wet_plan
from engine.s_database import load_s_database
from engine.lookups import (
    BIOSOLID_TYPES,
    DEAD_BIRD_DISPOSAL,
    EFFLUENT_SOURCES,
    LITTER_SOURCES,
    SOLID_SOURCES,
    WASTE_TYPES,
    APPLICATION_TYPES,
    county_names,
    rainfall_for_county,
)
from engine.manure import build_manure_view, gallons_from_acre_feet, moisture_from_dry_matter
from engine.models import PlanState
from engine.phosphorus_index import (
    APPENDIX5_RATE_ROWS,
    CLASSIFICATION_ROWS,
    COLUMN_FACTORS,
    EFFLUENT_NOTE,
    FACTOR_ORDER,
    RUNOFF_CODE_TO_OPTION,
    factors_for_region,
    score_phosphorus_index,
)
from engine.routing import RoutingError, next_step, pi_region, plan_destination
from .welcome_menu import SHEET_PAGES, SHORTCUT_BOTTOM, SHORTCUT_TOP

ROOT = Path(__file__).resolve().parent
app = FastAPI(title="Texas A&M 590 Organic Nutrient Management Plan")
app.mount("/static", StaticFiles(directory=ROOT / "static"), name="static")
# cache_size=0 avoids a Python 3.14 + Jinja2 LRU cache TypeError
templates = Jinja2Templates(
    env=Environment(
        loader=FileSystemLoader(str(ROOT / "templates")),
        autoescape=True,
        cache_size=0,
    )
)


def asset_version(name: str) -> str:
    """Cache-buster so an edited stylesheet is served without a hard browser reload."""
    try:
        return str(int((ROOT / "static" / name).stat().st_mtime))
    except OSError:
        return "0"


templates.env.globals["asset_version"] = asset_version

PLANS: dict[str, PlanState] = {}

WIZARD = [
    ("welcome", "Welcome"),
    ("general", "General"),
    ("buffers", "Application Areas"),
    ("operation", "Operation"),
    ("pi", "P Index"),
]


def _get_plan(request: Request) -> tuple[str, PlanState]:
    plan_id = request.cookies.get("plan_id")
    if plan_id and plan_id in PLANS:
        return plan_id, PLANS[plan_id]
    plan_id = uuid.uuid4().hex
    PLANS[plan_id] = PlanState()
    return plan_id, PLANS[plan_id]


def _attach_cookie(response, plan_id: str):
    response.set_cookie("plan_id", plan_id, httponly=True, samesite="lax")
    return response


def _ctx(request: Request, plan: PlanState, **extra: Any) -> dict[str, Any]:
    ctx = {
        "request": request,
        "plan": plan,
        "wizard": WIZARD,
        "waste_types": WASTE_TYPES,
        "counties": county_names(),
        "rainfall": rainfall_for_county(plan.county) if plan.county else None,
        "region": pi_region(plan),
        "destination": plan_destination(plan) if plan.waste_type else None,
    }
    ctx.update(extra)
    return ctx


def render(request: Request, name: str, plan: PlanState, status_code: int = 200, **extra: Any):
    return templates.TemplateResponse(
        request,
        name,
        _ctx(request, plan, **extra),
        status_code=status_code,
    )


@app.get("/")
async def welcome(request: Request):
    plan_id, plan = _get_plan(request)
    # Shortcuts "EXIT / SAVE" lands here with ?save=1 — persist, then show Saved.
    just_saved = False
    if request.query_params.get("save") == "1":
        _persist_plan(plan_id, plan)
        just_saved = True
    elif request.query_params.get("saved") == "1":
        just_saved = True
    response = render(
        request,
        "welcome.html",
        plan,
        step="welcome",
        just_saved=just_saved,
    )
    return _attach_cookie(response, plan_id)


@app.post("/reset")
async def reset(request: Request):
    plan_id, _ = _get_plan(request)
    PLANS[plan_id] = PlanState()
    return RedirectResponse("/", status_code=303)


# General!B6:B31, in sheet order
GENERAL_FIELDS = (
    "date",
    "farm_name",
    "farm_address",
    "farm_city_state",
    "farm_phone",
    "owner",
    "owner_address",
    "owner_address2",
    "owner_phone",
    "operator",
    "operator_address",
    "operator_address2",
    "operator_phone",
    "planner_name",
    "planner_position",
    "certificate_number",
    "expiration_date",
    "employer",
    "planner_mailing",
    "planner_city",
    "planner_phone",
    "county",
    "waste_type",
    "tmdl",
    "tceq_permitted",
    "permit_number",
)


@app.get("/plan/general")
async def general_get(request: Request):
    plan_id, plan = _get_plan(request)
    if not plan.date:
        plan.date = date.today().strftime("%m/%d/%Y")  # General!B6 = NOW()
    response = render(request, "general.html", plan, step="general", error=None)
    return _attach_cookie(response, plan_id)


@app.post("/plan/general")
async def general_post(request: Request):
    plan_id, plan = _get_plan(request)
    form = await request.form()
    for key in GENERAL_FIELDS:
        setattr(plan, key, str(form.get(key, "")).strip())
    if plan.tceq_permitted != "Yes":
        plan.permit_number = ""
    
    # Automatically set rainfall_class based on county
    if plan.county:
        rainfall = rainfall_for_county(plan.county)
        if rainfall:
            plan.rainfall_class = rainfall
    
    try:
        next_step(plan, "general")
    except RoutingError as exc:
        response = render(
            request, "general.html", plan, status_code=400, step="general", error=str(exc)
        )
        return _attach_cookie(response, plan_id)
    return _attach_cookie(RedirectResponse("/plan/buffers", status_code=303), plan_id)


BUFFER_ROW_KEYS = ("field_no", "total_acres", "fs", "fb", "rfb", "olea", "near_stream")
BUFFER_ROWS_SHOWN = 10


def _blank_buffer_row() -> dict[str, str]:
    return {key: "" for key in BUFFER_ROW_KEYS}


def _buffer_context(plan: PlanState, rows: list[dict[str, str]]) -> dict[str, Any]:
    """Only rows that pass validation are summarised, so the table can be half-filled."""
    ask_stream = asks_stream_question(rainfall_for_county(plan.county))
    try:
        fields = build_fields(rows)
    except BufferError:
        fields = []
    return {
        "rows": rows,
        "ask_stream": ask_stream,
        "fields": fields,
        "area_totals": totals(fields),
    }


@app.get("/plan/buffers")
async def buffers_get(request: Request):
    plan_id, plan = _get_plan(request)
    if not plan.waste_type:
        return RedirectResponse("/plan/general", status_code=303)
    rows = [dict(_blank_buffer_row(), **row) for row in plan.buffer_rows]
    while len(rows) < BUFFER_ROWS_SHOWN:
        rows.append(_blank_buffer_row())
    response = render(
        request, "buffers.html", plan, step="buffers", error=None, **_buffer_context(plan, rows)
    )
    return _attach_cookie(response, plan_id)


@app.post("/plan/buffers")
async def buffers_post(request: Request):
    plan_id, plan = _get_plan(request)
    form = await request.form()
    columns = {key: form.getlist(key) for key in BUFFER_ROW_KEYS}
    row_count = max((len(values) for values in columns.values()), default=0)
    rows = [
        {key: str(columns[key][i]).strip() if i < len(columns[key]) else "" for key in BUFFER_ROW_KEYS}
        for i in range(row_count)
    ]
    plan.buffer_rows = rows

    if form.get("action") == "add":
        rows = rows + [_blank_buffer_row() for _ in range(BUFFER_ROWS_SHOWN)]
        response = render(
            request, "buffers.html", plan, step="buffers", error=None, **_buffer_context(plan, rows)
        )
        return _attach_cookie(response, plan_id)

    error = None
    try:
        fields = build_fields(rows)
    except BufferError as exc:
        error = str(exc)
    if error:
        response = render(
            request,
            "buffers.html",
            plan,
            status_code=400,
            step="buffers",
            error=error,
            **_buffer_context(plan, rows),
        )
        return _attach_cookie(response, plan_id)
    dest = {"litter": "/plan/litter", "bio": "/plan/bio", "afo": "/plan/afo"}[
        next_step(plan, "buffers")
    ]
    return _attach_cookie(RedirectResponse(dest, status_code=303), plan_id)


LITTER_FIELDS = (
    "litter_analysis_date",
    "litter_source",
    "new_litter_operation",
    "litter_n",
    "litter_p",
    "litter_k",
    "litter_dry_matter",
    "litter_feed_tons",
    "poultry_operation",
    "cake_analysis_date",
    "cake_applied",
    "cake_n",
    "cake_p",
    "cake_k",
    "cake_dry_matter",
    "cake_feed_tons",
)
BIRD_FIELDS = (
    "market_bird_weight",
    "weeks_per_batch",
    "batches_per_year",
    "winter_batches",
    "summer_batches",
    "mortality_pct",
    "house_count",
    "house_size",
    "birds_winter",
    "birds_summer",
    "dead_bird_disposal",
)
BIO_FIELDS = (
    "plan_year",
    "biosolid_type",
    "biosolid_other",
    "biosolid_analysis_date",
    "biosolid_n",
    "biosolid_p",
    "biosolid_k",
    "biosolid_moisture",
    "site_generates_biosolids",
    "biosolid_dry_tons",
)
AFO_FIELDS = (
    "plan_year",
    "receiving_waste",
    "animal_count",
    "animal_weight",
    "days_confined",
    "hours_confined",
    "effluent_acre_feet",
    "effluent_units",
    "dry_tons_solids",
    "first_year_or_analysis",
)
ANALYSIS_FIELDS = (
    "application_type",
    "effluent_analysis_date",
    "effluent_source",
    "effluent_other",
    "effluent_n",
    "effluent_p",
    "effluent_k",
    "effluent_moisture",
    "solids_analysis_date",
    "solids_source",
    "solids_other",
    "solids_n",
    "solids_p",
    "solids_k",
    "solids_moisture",
)


def _apply_form(plan: PlanState, form, keys: tuple[str, ...]) -> None:
    for key in keys:
        setattr(plan, key, str(form.get(key, "")).strip())


def _calc_moisture(dry_matter: str) -> str:
    if dry_matter in ("", None):
        return ""
    try:
        return f"{moisture_from_dry_matter(dry_matter):g}"
    except (TypeError, ValueError):
        return ""


def _days_in_houses(plan: PlanState) -> str:
    try:
        return f"{float(plan.weeks_per_batch) * 7 * float(plan.batches_per_year):g}"
    except (TypeError, ValueError):
        return ""


def _first_operation_path(plan: PlanState) -> str:
    return {"litter": "/plan/litter", "bio": "/plan/bio", "afo": "/plan/afo"}[
        next_step(plan, "buffers")
    ]


def _step_url(step: str) -> str:
    """Map routing step names to site paths (Excel GoCmds sheet targets)."""
    return {
        "birds": "/plan/birds",
        "pi_report": "/plan/pi-report",
        "pi_east": "/plan/pi-east",
        "pi_west": "/plan/pi-west",
        "pi": "/plan/pi-report",
        "crops": "/plan/crops",
        "runoff": "/plan/runoff",
    }.get(step, "/plan/pi-report")


def _pi_eval_path(plan: PlanState) -> str:
    """go_PI_Report_EastTXWestTX destination."""
    return _step_url(next_step(plan, "pi_report"))


@app.get("/plan/operation")
async def operation_get(request: Request):
    """Excel opened one sheet at a time; keep this URL as a jump to the first of those sheets."""
    plan_id, plan = _get_plan(request)
    if not plan.waste_type:
        return RedirectResponse("/plan/general", status_code=303)
    return _attach_cookie(RedirectResponse(_first_operation_path(plan), status_code=303), plan_id)


@app.get("/plan/litter")
async def litter_get(request: Request):
    plan_id, plan = _get_plan(request)
    if plan.waste_type != "Dry Poultry":
        return RedirectResponse("/plan/general", status_code=303)
    response = render(
        request,
        "litter.html",
        plan,
        step="operation",
        error=None,
        litter_sources=LITTER_SOURCES,
        litter_moisture=_calc_moisture(plan.litter_dry_matter),
        cake_moisture=_calc_moisture(plan.cake_dry_matter),
    )
    return _attach_cookie(response, plan_id)


@app.post("/plan/litter")
async def litter_post(request: Request):
    plan_id, plan = _get_plan(request)
    _apply_form(plan, await request.form(), LITTER_FIELDS)
    if plan.cake_applied == "No":
        if not plan.cake_dry_matter:
            plan.cake_dry_matter = "55"
        if not plan.cake_feed_tons:
            plan.cake_feed_tons = "0"
    try:
        nxt = next_step(plan, "litter")
    except RoutingError as exc:
        response = render(
            request,
            "litter.html",
            plan,
            status_code=400,
            step="operation",
            error=str(exc),
            litter_sources=LITTER_SOURCES,
            litter_moisture=_calc_moisture(plan.litter_dry_matter),
            cake_moisture=_calc_moisture(plan.cake_dry_matter),
        )
        return _attach_cookie(response, plan_id)
    dest = _step_url(nxt)
    return _attach_cookie(RedirectResponse(dest, status_code=303), plan_id)


@app.get("/plan/birds")
async def birds_get(request: Request):
    plan_id, plan = _get_plan(request)
    if plan.waste_type != "Dry Poultry" or plan.poultry_operation != "Yes":
        return RedirectResponse("/plan/litter", status_code=303)
    response = render(
        request,
        "birds.html",
        plan,
        step="operation",
        error=None,
        dead_bird=DEAD_BIRD_DISPOSAL,
        days_in_houses=_days_in_houses(plan),
    )
    return _attach_cookie(response, plan_id)


@app.post("/plan/birds")
async def birds_post(request: Request):
    plan_id, plan = _get_plan(request)
    _apply_form(plan, await request.form(), BIRD_FIELDS)
    nxt = next_step(plan, "birds")
    dest = _step_url(nxt)
    return _attach_cookie(RedirectResponse(dest, status_code=303), plan_id)


@app.get("/plan/bio")
async def bio_get(request: Request):
    """BioInfo — open from wizard or Shortcuts (Excel go_BioInfo)."""
    plan_id, plan = _get_plan(request)
    response = render(
        request,
        "bio.html",
        plan,
        step="operation",
        error=None,
        biosolid_types=BIOSOLID_TYPES,
    )
    return _attach_cookie(response, plan_id)


@app.post("/plan/bio")
async def bio_post(request: Request):
    plan_id, plan = _get_plan(request)
    _apply_form(plan, await request.form(), BIO_FIELDS)
    if plan.biosolid_type != "Other":
        plan.biosolid_other = ""
    if plan.site_generates_biosolids != "Yes":
        plan.biosolid_dry_tons = ""
    try:
        nxt = next_step(plan, "bio")
    except RoutingError as exc:
        response = render(
            request,
            "bio.html",
            plan,
            status_code=400,
            step="operation",
            error=str(exc),
            biosolid_types=BIOSOLID_TYPES,
        )
        return _attach_cookie(response, plan_id)
    return _attach_cookie(RedirectResponse(_step_url(nxt), status_code=303), plan_id)


@app.get("/plan/afo")
async def afo_get(request: Request):
    """AFOInfo — open from wizard or Shortcuts (Excel go_Welcome_AFOInfo)."""
    plan_id, plan = _get_plan(request)
    gallons = ""
    if plan.effluent_acre_feet not in ("", None):
        try:
            gallons = f"{gallons_from_acre_feet(plan.effluent_acre_feet):g}"
        except (TypeError, ValueError):
            gallons = ""
    response = render(
        request,
        "afo.html",
        plan,
        step="operation",
        error=None,
        effluent_gallons=gallons,
    )
    return _attach_cookie(response, plan_id)


@app.post("/plan/afo")
async def afo_post(request: Request):
    plan_id, plan = _get_plan(request)
    form = await request.form()
    _apply_form(plan, form, AFO_FIELDS)
    if str(form.get("next", "proceed")).strip() == "welcome":
        return _attach_cookie(RedirectResponse("/", status_code=303), plan_id)
    # Excel Proceed to Next Entry → AnalysisInfo for AFO / egg paths.
    if plan.waste_type in ("Egg Operation", "Other AFO-CAFO Waste Plan", ""):
        try:
            next_step(plan, "afo")
        except RoutingError as exc:
            gallons = ""
            if plan.effluent_acre_feet not in ("", None):
                try:
                    gallons = f"{gallons_from_acre_feet(plan.effluent_acre_feet):g}"
                except (TypeError, ValueError):
                    gallons = ""
            response = render(
                request,
                "afo.html",
                plan,
                status_code=400,
                step="operation",
                error=str(exc),
                effluent_gallons=gallons,
            )
            return _attach_cookie(response, plan_id)
    return _attach_cookie(RedirectResponse("/plan/analysis", status_code=303), plan_id)


@app.get("/plan/analysis")
async def analysis_get(request: Request):
    """AnalysisInfo — open from wizard or Shortcuts (Excel go_Welcome_AnalysisInfo)."""
    plan_id, plan = _get_plan(request)
    response = render(
        request,
        "analysis.html",
        plan,
        step="operation",
        error=None,
        application_types=APPLICATION_TYPES,
        effluent_sources=EFFLUENT_SOURCES,
        solid_sources=SOLID_SOURCES,
    )
    return _attach_cookie(response, plan_id)


@app.post("/plan/analysis")
async def analysis_post(request: Request):
    plan_id, plan = _get_plan(request)
    form = await request.form()
    _apply_form(plan, form, ANALYSIS_FIELDS)
    if plan.effluent_source != "Other Effluent":
        plan.effluent_other = ""
    if plan.solids_source != "Other Solids":
        plan.solids_other = ""
    if str(form.get("next", "proceed")).strip() == "welcome":
        return _attach_cookie(RedirectResponse("/", status_code=303), plan_id)
    try:
        nxt = next_step(plan, "analysis")
    except RoutingError as exc:
        # Opened from Shortcuts with a non-AFO waste type — still save and continue.
        if plan.waste_type not in ("Egg Operation", "Other AFO-CAFO Waste Plan", ""):
            return _attach_cookie(RedirectResponse("/plan/pi-report", status_code=303), plan_id)
        response = render(
            request,
            "analysis.html",
            plan,
            status_code=400,
            step="operation",
            error=str(exc),
            application_types=APPLICATION_TYPES,
            effluent_sources=EFFLUENT_SOURCES,
            solid_sources=SOLID_SOURCES,
        )
        return _attach_cookie(response, plan_id)
    return _attach_cookie(RedirectResponse(_step_url(nxt), status_code=303), plan_id)


@app.get("/plan/pi")
async def pi_get(request: Request):
    """Wizard 'P Index' step — Excel opens PI_Report as the hub first."""
    plan_id, plan = _get_plan(request)
    return _attach_cookie(RedirectResponse("/plan/pi-report", status_code=303), plan_id)


@app.post("/plan/pi")
async def pi_post(request: Request):
    plan_id, plan = _get_plan(request)
    form = dict(await request.form())
    plan.pi_crop = str(form.get("pi_crop", "")).strip()
    plan.pi_lmu = str(form.get("pi_lmu", "")).strip()
    plan.pi_slope = str(form.get("pi_slope", "")).strip()
    selections = {key: str(form.get(key, "")).strip() for key in FACTOR_ORDER}
    for key, value in selections.items():
        setattr(plan, f"pi_{key}", value)
    region = pi_region(plan) or "east"
    current = selections
    try:
        result = score_phosphorus_index(selections, region=region)
    except ValueError as exc:
        response = render(
            request,
            "pi.html",
            plan,
            status_code=400,
            step="pi",
            region=region,
            factors=factors_for_region(region),
            factor_order=FACTOR_ORDER,
            current=current,
            error=str(exc),
            result=None,
        )
        return _attach_cookie(response, plan_id)

    record = {
        "crop": plan.pi_crop,
        "lmu": plan.pi_lmu,
        "slope": plan.pi_slope,
        "total": result.total,
        "classification": result.classification,
        "region": result.region,
        "factors": [
            {"key": f.key, "label": f.label, "choice": f.choice, "points": f.points}
            for f in result.factors
        ],
    }
    plan.pi_fields.append(record)
    response = render(
        request,
        "pi.html",
        plan,
        step="pi",
        region=region,
        factors=factors_for_region(region),
        factor_order=FACTOR_ORDER,
        current=current,
        error=None,
        result=result,
    )
    return _attach_cookie(response, plan_id)


@app.get("/plan/pi-report")
async def pi_report_get(request: Request):
    plan_id, plan = _get_plan(request)
    region = pi_region(plan)
    response = render(
        request,
        "pi_report.html",
        plan,
        step="pi",
        pi_region_name=region,
        pi_eval_path=_pi_eval_path(plan),
        pi_eval_label="Texas P Index (Tech Note 15)",
        posted=request.query_params.get("posted") == "1",
    )
    return _attach_cookie(response, plan_id)


@app.get("/plan/nmp")
async def nmp_get(request: Request):
    """Biosolids NMP — same printed document as Shortcuts → Bio-Solid Plan."""
    plan_id, plan = _get_plan(request)
    response = render(
        request,
        "biosolid_plan.html",
        plan,
        step="nmp",
        doc=build_biosolid_plan(plan),
    )
    return _attach_cookie(response, plan_id)


def _pi_current(plan: PlanState) -> dict[str, str]:
    return {key: str(getattr(plan, f"pi_{key}", "") or "") for key in FACTOR_ORDER}


def _crop_names() -> list[str]:
    return list(load_s_database().crop_names)


PI_RATING_OPTIONS = ("Very Low - Low", "Medium", "High", "Very High")


def _pi_page_context(
    region: str,
    current: dict[str, str],
    error=None,
    result=None,
    edit_index: int | None = None,
    plan: PlanState | None = None,
) -> dict[str, Any]:
    """Build PI worksheet context. Tech Note 15 Nov 2026 is statewide Texas."""
    east = region == "east"
    # Prefill runoff from Table 2 calculator codes when the PI cell is empty.
    current = dict(current)
    if plan is not None and not (current.get("runoff") or "").strip():
        code = (plan.runoff_class or "").strip().upper()
        mapped = RUNOFF_CODE_TO_OPTION.get(code)
        if mapped:
            current["runoff"] = mapped
    return {
        "step": "pi",
        "region": region,
        "region_label": "Texas",
        "tech_note": "Agronomy Tech Note 15 (Revised November 2026)",
        "rainfall_hint": ">25.0 inches" if east else "<25.0 inches" if region == "west" else "",
        "from_key": "pi_east" if east else "pi_west",
        "factors": factors_for_region(region),
        "factor_order": FACTOR_ORDER,
        "column_factors": COLUMN_FACTORS,
        "classification_rows": CLASSIFICATION_ROWS,
        "appendix5_rows": APPENDIX5_RATE_ROWS,
        "effluent_note": EFFLUENT_NOTE,
        "crop_names": _crop_names(),
        "current": current,
        "error": error,
        "result": result,
        "edit_index": edit_index,
    }


def _load_pi_row_into_plan(plan: PlanState, index: int) -> str | None:
    """Copy a posted PI Report row back into the working worksheet fields."""
    if index < 0 or index >= len(plan.pi_fields):
        return None
    row = plan.pi_fields[index]
    plan.pi_crop = str(row.get("crop", "") or "")
    plan.pi_lmu = str(row.get("lmu", "") or "")
    plan.pi_slope = str(row.get("slope", "") or "")
    plan.pi_impaired = str(row.get("impaired", "") or "")
    plan.pi_soil_test_date = str(row.get("soil_test_date", "") or "")
    plan.pi_edit_index = str(index)
    for factor in row.get("factors") or []:
        key = factor.get("key")
        choice = factor.get("choice", "")
        if key in FACTOR_ORDER:
            setattr(plan, f"pi_{key}", str(choice or ""))
    return str(row.get("region") or "")


async def _pi_post(request: Request, region: str):
    plan_id, plan = _get_plan(request)
    form = dict(await request.form())
    plan.pi_crop = str(form.get("pi_crop", "")).strip()
    plan.pi_lmu = str(form.get("pi_lmu", "")).strip()
    plan.pi_slope = str(form.get("pi_slope", "")).strip()
    plan.pi_impaired = str(form.get("pi_impaired", "")).strip().upper()
    plan.pi_soil_test_date = str(form.get("pi_soil_test_date", "")).strip()
    edit_raw = str(form.get("edit_index", "")).strip()
    edit_index: int | None = None
    if edit_raw.isdigit():
        edit_index = int(edit_raw)

    selections = {key: str(form.get(key, "")).strip() for key in FACTOR_ORDER}
    for key, value in selections.items():
        setattr(plan, f"pi_{key}", value)
    try:
        result = score_phosphorus_index(selections, region=region)
    except ValueError as exc:
        response = render(
            request,
            "pi_eval.html",
            plan,
            status_code=400,
            **_pi_page_context(
                region, selections, error=str(exc), edit_index=edit_index, plan=plan
            ),
        )
        return _attach_cookie(response, plan_id)

    record = {
        "crop": plan.pi_crop,
        "lmu": plan.pi_lmu,
        "slope": plan.pi_slope,
        "impaired": plan.pi_impaired,
        "soil_test_date": plan.pi_soil_test_date,
        "curve_number": plan.curve_number or plan.pi_curve_number or "",
        "total": result.total,
        "classification": result.classification,
        "region": result.region,
        "factors": [
            {"key": f.key, "label": f.label, "choice": f.choice, "points": f.points}
            for f in result.factors
        ],
    }
    if edit_index is not None and 0 <= edit_index < len(plan.pi_fields):
        plan.pi_fields[edit_index] = record
    else:
        plan.pi_fields.append(record)
    plan.pi_edit_index = ""
    # Excel Post_EastTX / Post_WestTX writes into PI_Report; return there next.
    return _attach_cookie(
        RedirectResponse("/plan/pi-report?posted=1", status_code=303),
        plan_id,
    )


def _pi_eval_get(request: Request, region: str):
    plan_id, plan = _get_plan(request)
    edit_index: int | None = None
    edit_raw = request.query_params.get("edit")
    if edit_raw is not None and str(edit_raw).isdigit():
        idx = int(edit_raw)
        loaded_region = _load_pi_row_into_plan(plan, idx)
        if loaded_region is not None:
            edit_index = idx
            if loaded_region in {"east", "west"}:
                region = loaded_region
    response = render(
        request,
        "pi_eval.html",
        plan,
        **_pi_page_context(
            region, _pi_current(plan), edit_index=edit_index, plan=plan
        ),
    )
    return _attach_cookie(response, plan_id)


@app.get("/plan/pi-west")
async def pi_west_get(request: Request):
    return _pi_eval_get(request, "west")


@app.post("/plan/pi-west")
async def pi_west_post(request: Request):
    return await _pi_post(request, "west")


@app.get("/plan/pi-east")
async def pi_east_get(request: Request):
    return _pi_eval_get(request, "east")


@app.post("/plan/pi-east")
async def pi_east_post(request: Request):
    return await _pi_post(request, "east")


@app.post("/plan/pi-report/delete/{index}")
async def pi_report_delete(request: Request, index: int):
    plan_id, plan = _get_plan(request)
    if 0 <= index < len(plan.pi_fields):
        plan.pi_fields.pop(index)
    return _attach_cookie(RedirectResponse("/plan/pi-report", status_code=303), plan_id)

@app.get("/plan/runoff")
async def runoff_get(request: Request):
    from engine.runoff import runoff_page_context

    plan_id, plan = _get_plan(request)
    # Track which PI page we came from (pi_west or pi_east)
    came_from = request.query_params.get("from", "pi_report")
    response = render(
        request,
        "runoff.html",
        plan,
        step="pi",
        came_from=came_from,
        **runoff_page_context(),
    )
    return _attach_cookie(response, plan_id)


@app.post("/plan/runoff")
async def runoff_post(request: Request):
    from engine.runoff import get_curve_number, get_runoff_class, normalize_cover_type

    plan_id, plan = _get_plan(request)
    form = await request.form()

    # Track which PI page we came from
    came_from = (form.get("came_from") or "pi_report").strip()

    # Store runoff form values (names match Excel/PDF worksheet)
    plan.cover_type = normalize_cover_type((form.get("cover_type") or "").strip())
    plan.hydrologic_condition = (form.get("hydrologic_condition") or "").strip()
    plan.soil_group = (form.get("soil_group") or "").strip()
    plan.field_slope = (form.get("field_slope") or "").strip()

    # Calculate curve number (condition may be blank for some cover types)
    if plan.cover_type and plan.soil_group:
        cn = get_curve_number(plan.cover_type, plan.hydrologic_condition, plan.soil_group)
        if cn:
            plan.curve_number = str(cn)

    # Calculate runoff class
    if plan.curve_number and plan.field_slope:
        try:
            cn_int = int(plan.curve_number)
            runoff = get_runoff_class(cn_int, plan.field_slope)
            if runoff:
                plan.runoff_class = runoff
        except (ValueError, TypeError):
            pass

    # Map came_from to URL
    url_map = {
        "pi_west": "/plan/pi-west",
        "pi_east": "/plan/pi-east",
        "pi_report": "/plan/pi-report",
    }
    dest = url_map.get(came_from, "/plan/pi-report")
    return _attach_cookie(RedirectResponse(dest, status_code=303), plan_id)


@app.get("/plan/crops")
async def crops_get(request: Request):
    plan_id, plan = _get_plan(request)
    pi_by_lmu = {
        str(row.get("lmu", "")).strip(): {
            "crop": row.get("crop", ""),
            "classification": row.get("classification", ""),
        }
        for row in plan.pi_fields
        if str(row.get("lmu", "")).strip()
    }
    first = plan.pi_fields[0] if plan.pi_fields else {}
    response = render(
        request,
        "crops.html",
        plan,
        step="crops",
        error=None,
        crop_names=_crop_names(),
        pi_ratings=PI_RATING_OPTIONS,
        pi_by_lmu=pi_by_lmu,
        default_lmu=str(first.get("lmu", "") or ""),
        default_crop=str(first.get("crop", "") or ""),
        default_pi_rating=str(first.get("classification", "") or ""),
    )
    return _attach_cookie(response, plan_id)


@app.post("/plan/crops")
async def crops_post(request: Request):
    plan_id, plan = _get_plan(request)
    form = await request.form()

    # Store crop information
    plan.soil_n = str(form.get("soil_n", "")).strip()
    plan.soil_p = str(form.get("soil_p", "")).strip()
    plan.soil_k = str(form.get("soil_k", "")).strip()
    plan.lime = str(form.get("lime", "")).strip()
    plan.lmu_field = str(form.get("lmu_field", "")).strip()
    plan.crop_name = str(form.get("crop_name", "")).strip()
    plan.appl_area_acres = str(form.get("appl_area_acres", "")).strip()
    plan.waste_use = str(form.get("waste_use", "")).strip()
    plan.plant_analysis = str(form.get("plant_analysis", "")).strip()
    plan.percent_n = str(form.get("percent_n", "")).strip()
    plan.percent_p = str(form.get("percent_p", "")).strip()
    plan.percent_k = str(form.get("percent_k", "")).strip()
    plan.yield_value = str(form.get("yield_value", "")).strip()
    plan.yield_unit = str(form.get("yield_unit", "")).strip()
    plan.runoff_potential = str(form.get("runoff_potential", "")).strip()
    plan.dry_poultry_type = str(form.get("dry_poultry_type", "")).strip()
    # Keep effluent_solids_type in sync with Waste Type (Effluent/Solids)
    if plan.waste_use == "Effluent":
        plan.effluent_solids_type = "E"
    elif plan.waste_use == "Solids":
        plan.effluent_solids_type = "S"

    # Plan type comes from General; Waste Type here is Effluent vs Solids only.
    plan_type = (plan.waste_type or "").lower()
    material = (plan.waste_use or "").lower()

    if "biosolid" in plan_type:
        return _attach_cookie(RedirectResponse("/plan/adj-solids", status_code=303), plan_id)
    if "egg" in plan_type:
        return _attach_cookie(RedirectResponse("/plan/adj-solids", status_code=303), plan_id)
    if material == "effluent":
        return _attach_cookie(RedirectResponse("/plan/awc", status_code=303), plan_id)
    return _attach_cookie(RedirectResponse("/plan/adj-solids", status_code=303), plan_id)

@app.get("/plan/awc")
async def awc_get(request: Request):
    plan_id, plan = _get_plan(request)
    response = render(
        request,
        "awc.html",
        plan,
        step="awc",
        error=None,
    )
    return _attach_cookie(response, plan_id)


@app.post("/plan/awc")
async def awc_post(request: Request):
    plan_id, plan = _get_plan(request)
    form = await request.form()
    
    # Store AWC information
    plan.soil_series = str(form.get("soil_series", "")).strip()
    plan.soil_texture = str(form.get("soil_texture", "")).strip()
    plan.slope_percent = str(form.get("slope_percent", "")).strip()
    plan.available_water_capacity = str(form.get("available_water_capacity", "")).strip()
    plan.rooting_depth = str(form.get("rooting_depth", "")).strip()
    plan.soil_map_unit = str(form.get("soil_map_unit", "")).strip()
    plan.water_holding_capacity = str(form.get("water_holding_capacity", "")).strip()
    plan.drainage_class = str(form.get("drainage_class", "")).strip()
    plan.infiltration_rate = str(form.get("infiltration_rate", "")).strip()
    plan.awc_notes = str(form.get("awc_notes", "")).strip()
    
    # After AWC, always go to AdjEff (for effluent-related applications)
    return _attach_cookie(RedirectResponse("/plan/adj-eff", status_code=303), plan_id)


@app.get("/plan/adj-solids")
async def adj_solids_get(request: Request):
    plan_id, plan = _get_plan(request)
    response = render(
        request,
        "adj_solids.html",
        plan,
        step="adj_solids",
        error=None,
    )
    return _attach_cookie(response, plan_id)


@app.post("/plan/adj-solids")
async def adj_solids_post(request: Request):
    plan_id, plan = _get_plan(request)
    form = await request.form()

    # Store solids adjustment information (Excel AdjSolids yellow cells)
    plan.solids_rate = str(
        form.get("solids_rate") or form.get("solids_percent") or ""
    ).strip()
    plan.solids_application_type = str(form.get("application_type", "")).strip()
    plan.solids_tons_per_acre = str(
        form.get("tons_per_acre") or form.get("planned_tons_acre") or ""
    ).strip()
    plan.solids_notes = str(form.get("solids_notes", "")).strip()
    if form.get("lmu_field") is not None:
        plan.lmu_field = str(form.get("lmu_field", "")).strip()
    if form.get("acres") is not None:
        plan.appl_area_acres = str(form.get("acres", "")).strip()
    if form.get("crop_management") is not None:
        plan.crop_name = str(form.get("crop_management", "")).strip()

    next_action = str(form.get("next", "nmp")).strip()
    if next_action == "welcome":
        dest_path = "/"
    elif next_action == "tables":
        dest_path = "/plan/summary"
    else:
        # Proceed to NMP — Excel go_AdjSolids_CNMP
        # Dry Poultry always opens the chicken printed plan after AdjSolids.
        if plan.waste_type == "Dry Poultry":
            if plan.poultry_operation == "No":
                dest_path = "/sheet/np-chicken"
            else:
                dest_path = "/sheet/chicken-plan"
        elif plan.waste_type == "Biosolids":
            dest_path = "/plan/nmp"
        else:
            dest = plan_destination(plan) if plan.waste_type else ""
            dest_path = _printed_plan_path(dest) if dest else "/plan/summary"
            dest_path = dest_path or "/plan/summary"

    return _attach_cookie(RedirectResponse(dest_path, status_code=303), plan_id)


@app.get("/plan/adj-eff")
async def adj_eff_get(request: Request):
    plan_id, plan = _get_plan(request)
    response = render(
        request,
        "adj_eff.html",
        plan,
        step="adj_eff",
        error=None,
    )
    return _attach_cookie(response, plan_id)


@app.post("/plan/adj-eff")
async def adj_eff_post(request: Request):
    plan_id, plan = _get_plan(request)
    form = await request.form()
    
    # Store effluent adjustment information
    plan.effluent_rate = str(form.get("effluent_rate", "")).strip()
    plan.effluent_application_unit = str(form.get("application_unit", "")).strip()
    plan.effluent_application_type = str(form.get("application_type", "")).strip()
    plan.effluent_planned_amount = str(form.get("planned_amount", "")).strip()
    plan.effluent_notes = str(form.get("effluent_notes", "")).strip()
    
    # Check if Both effluent and solids
    application_type = plan.application_type or ""
    if "Both" in application_type:
        # Route to AdjSolids if both
        return _attach_cookie(RedirectResponse("/plan/adj-solids", status_code=303), plan_id)
    else:
        # Route to PI Report if effluent only
        return _attach_cookie(RedirectResponse("/plan/pi-report", status_code=303), plan_id)


@app.get("/plan/instructions")
async def instructions(request: Request):
    plan_id, plan = _get_plan(request)
    response = render(request, "instructions.html", plan, step="welcome")
    return _attach_cookie(response, plan_id)


@app.get("/plan/instructions/excel")
async def excel_instructions(request: Request):
    plan_id, plan = _get_plan(request)
    response = render(request, "excel_instructions.html", plan, step="welcome")
    return _attach_cookie(response, plan_id)


@app.get("/plan/shortcuts")
async def shortcuts(request: Request):
    plan_id, plan = _get_plan(request)
    response = render(
        request,
        "shortcuts.html",
        plan,
        step="welcome",
        shortcut_top=SHORTCUT_TOP,
        shortcut_bottom=SHORTCUT_BOTTOM,
    )
    return _attach_cookie(response, plan_id)


@app.get("/plan/tceq-print")
async def tceq_print(request: Request):
    """Excel PrintAllEntrySheets — printable input worksheets for TCEQ."""
    from engine.tceq_entries import tceq_packet_context

    plan_id, plan = _get_plan(request)
    response = render(
        request,
        "tceq_print.html",
        plan,
        step="welcome",
        **tceq_packet_context(plan),
    )
    return _attach_cookie(response, plan_id)


def _persist_plan(plan_id: str, plan: PlanState) -> bool:
    """Write the current plan JSON so Save Your Plan has a durable copy locally."""
    try:
        save_dir = ROOT / "saves"
        save_dir.mkdir(parents=True, exist_ok=True)
        path = save_dir / f"{plan_id}.json"
        path.write_text(json.dumps(plan.to_dict(), indent=2), encoding="utf-8")
        # Keep the in-memory plan (already the source of truth for the session).
        PLANS[plan_id] = plan
        return True
    except OSError:
        # Still treat session retention as saved when disk is read-only (e.g. some hosts).
        PLANS[plan_id] = plan
        return True


@app.post("/plan/save")
async def save_plan_post(request: Request):
    """Save the current plan in place (JSON for Welcome button; otherwise stay on home)."""
    plan_id, plan = _get_plan(request)
    saved = _persist_plan(plan_id, plan)
    accept = (request.headers.get("accept") or "").lower()
    if "application/json" in accept:
        response = JSONResponse({"saved": bool(saved)})
        return _attach_cookie(response, plan_id)
    return _attach_cookie(RedirectResponse("/?saved=1", status_code=303), plan_id)


@app.get("/plan/save")
async def save_page(request: Request):
    """Legacy link — save, then return home (no separate save page)."""
    plan_id, plan = _get_plan(request)
    _persist_plan(plan_id, plan)
    return _attach_cookie(RedirectResponse("/?saved=1", status_code=303), plan_id)


@app.get("/plan/save.json")
async def save_json(request: Request):
    plan_id, plan = _get_plan(request)
    _persist_plan(plan_id, plan)
    name = plan.farm_name.replace(" ", "_") if plan.farm_name else "nmp_plan"
    response = JSONResponse(plan.to_dict())
    response.headers["Content-Disposition"] = f'attachment; filename="{name}.json"'
    _attach_cookie(response, plan_id)
    return response


def _printed_plan_path(excel_name: str) -> str | None:
    for slug, meta in PRINTED_PLANS.items():
        if meta["excel"] == excel_name:
            return f"/sheet/{slug}"
    return None


@app.get("/plan/summary")
async def plan_summary_get(request: Request):
    """Excel Tables sheet — print-only Tables 1–12 (go_Tables)."""
    from engine.tables_report import build_tables_view

    plan_id, plan = _get_plan(request)
    doc = build_tables_view(plan)
    dest = plan_destination(plan) if plan.waste_type else ""
    response = render(
        request,
        "tables.html",
        plan,
        step="welcome",
        doc=doc,
        destination=dest or None,
        destination_path=_printed_plan_path(dest) if dest else None,
    )
    return _attach_cookie(response, plan_id)


@app.get("/sheet/birds")
async def birds_sheet_get(request: Request):
    """Excel Birds sheet — calculated from BirdInfo; opened via go_Birds shortcut."""
    plan_id, plan = _get_plan(request)
    response = render(
        request,
        "birds_sheet.html",
        plan,
        step="operation",
        calc=calculate_birds(plan),
    )
    return _attach_cookie(response, plan_id)


@app.get("/sheet/s")
async def s_database_get(request: Request):
    """Excel S sheet book-value + crop rate reference tables."""
    plan_id, plan = _get_plan(request)
    q = str(request.query_params.get("q") or "").strip()
    response = render(
        request,
        "s_database.html",
        plan,
        step="welcome",
        view=load_s_database(filter_q=q),
    )
    return _attach_cookie(response, plan_id)


@app.get("/sheet/cover")
async def cover_sheet_get(request: Request):
    """Excel Cover sheet — printed signature page fed by General."""
    plan_id, plan = _get_plan(request)
    response = render(
        request,
        "cover.html",
        plan,
        step="welcome",
        cover=build_cover(plan),
    )
    return _attach_cookie(response, plan_id)


def _actual_appl_context(plan: PlanState, rows: list[dict[str, str]], *, error=None, saved=False):
    view = build_view(plan, rows)
    return {
        "step": "welcome",
        "rows": rows,
        "view": view,
        "error": error,
        "saved": saved,
    }


@app.get("/sheet/manure")
async def manure_sheet_get(request: Request):
    """Excel Manure sheet — analysis % → lb nutrient conversions (print view)."""
    plan_id, plan = _get_plan(request)
    response = render(
        request,
        "manure.html",
        plan,
        step="welcome",
        doc=build_manure_view(plan),
    )
    return _attach_cookie(response, plan_id)


@app.get("/sheet/actual-appl")
async def actual_appl_get(request: Request):
    """Excel ActualAppl — print-only documentation of actual application."""
    plan_id, plan = _get_plan(request)
    rows = seed_rows(plan)
    response = render(request, "actual_appl.html", plan, **_actual_appl_context(plan, rows))
    return _attach_cookie(response, plan_id)


@app.post("/sheet/actual-appl")
async def actual_appl_post(request: Request):
    """Editing is disabled — ActualAppl is print-only like the Excel documentation printout."""
    return RedirectResponse("/sheet/actual-appl", status_code=303)


@app.get("/sheet/chicken-plan")
async def chicken_plan_page(request: Request):
    plan_id, plan = _get_plan(request)
    response = render(
        request,
        "chicken_plan.html",
        plan,
        step="welcome",
        doc=build_chicken_plan(plan),
    )
    return _attach_cookie(response, plan_id)


@app.get("/sheet/egg-plan")
async def egg_plan_page(request: Request):
    plan_id, plan = _get_plan(request)
    response = render(
        request,
        "egg_plan.html",
        plan,
        step="welcome",
        doc=build_egg_plan(plan),
    )
    return _attach_cookie(response, plan_id)


@app.get("/sheet/wet-plan")
async def wet_plan_page(request: Request):
    plan_id, plan = _get_plan(request)
    response = render(
        request,
        "wet_plan.html",
        plan,
        step="welcome",
        doc=build_wet_plan(plan),
    )
    return _attach_cookie(response, plan_id)


@app.get("/sheet/dry-plan")
async def dry_plan_page(request: Request):
    plan_id, plan = _get_plan(request)
    response = render(
        request,
        "dry_plan.html",
        plan,
        step="welcome",
        doc=build_dry_plan(plan),
    )
    return _attach_cookie(response, plan_id)


@app.get("/sheet/wet-dry-plan")
async def wet_dry_plan_page(request: Request):
    plan_id, plan = _get_plan(request)
    response = render(
        request,
        "wet_dry_plan.html",
        plan,
        step="welcome",
        doc=build_wet_dry_plan(plan),
    )
    return _attach_cookie(response, plan_id)


@app.get("/sheet/biosolid-plan")
async def biosolid_plan_page(request: Request):
    plan_id, plan = _get_plan(request)
    response = render(
        request,
        "biosolid_plan.html",
        plan,
        step="welcome",
        doc=build_biosolid_plan(plan),
    )
    return _attach_cookie(response, plan_id)


@app.get("/sheet/np-solids")
async def np_solids_plan_page(request: Request):
    plan_id, plan = _get_plan(request)
    response = render(
        request,
        "np_solids_plan.html",
        plan,
        step="welcome",
        doc=build_np_solids_plan(plan),
    )
    return _attach_cookie(response, plan_id)


@app.get("/sheet/np-both")
async def np_both_plan_page(request: Request):
    plan_id, plan = _get_plan(request)
    response = render(
        request,
        "np_both_plan.html",
        plan,
        step="welcome",
        doc=build_np_both_plan(plan),
    )
    return _attach_cookie(response, plan_id)


@app.get("/sheet/np-eff")
async def np_eff_plan_page(request: Request):
    plan_id, plan = _get_plan(request)
    response = render(
        request,
        "np_eff_plan.html",
        plan,
        step="welcome",
        doc=build_np_eff_plan(plan),
    )
    return _attach_cookie(response, plan_id)


@app.get("/sheet/np-chicken")
async def np_ck_plan_page(request: Request):
    plan_id, plan = _get_plan(request)
    response = render(
        request,
        "np_ck_plan.html",
        plan,
        step="welcome",
        doc=build_np_ck_plan(plan),
    )
    return _attach_cookie(response, plan_id)


@app.get("/sheet/{slug}")
async def sheet_page(request: Request, slug: str):
    plan_id, plan = _get_plan(request)
    if slug in PRINTED_PLANS:
        response = render(
            request,
            "printed_plan.html",
            plan,
            step="welcome",
            doc=build_printed_plan(plan, slug),
        )
        return _attach_cookie(response, plan_id)
    if slug not in SHEET_PAGES:
        raise HTTPException(status_code=404, detail="Unknown sheet")
    response = render(request, "sheet.html", plan, step="welcome", sheet=SHEET_PAGES[slug])
    return _attach_cookie(response, plan_id)

