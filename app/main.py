from __future__ import annotations

import uuid
from datetime import date
from pathlib import Path
from typing import Any

from fastapi import FastAPI, Form, HTTPException, Request
from fastapi.responses import JSONResponse, RedirectResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from jinja2 import Environment, FileSystemLoader

from engine.buffers import BufferError, asks_stream_question, build_fields, totals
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
from engine.manure import effluent_nutrients, gallons_from_acre_feet, moisture_from_dry_matter, solids_nutrients
from engine.models import PlanState
from engine.phosphorus_index import FACTOR_ORDER, FACTORS, score_phosphorus_index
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
    ("manure", "Nutrients"),
    ("summary", "Plan"),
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
    response = render(
        request,
        "welcome.html",
        plan,
        step="welcome",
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
    # Map routing step to URL
    url_map = {
        "birds": "/plan/birds",
        "pi_east": "/plan/pi-east",
        "pi_west": "/plan/pi-west",
        "pi": "/plan/pi",
    }
    dest = url_map.get(nxt, "/plan/pi")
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
    # Map routing step to URL
    url_map = {
        "pi_east": "/plan/pi-east",
        "pi_west": "/plan/pi-west",
        "pi": "/plan/pi",
    }
    dest = url_map.get(nxt, "/plan/pi")
    return _attach_cookie(RedirectResponse(dest, status_code=303), plan_id)


@app.get("/plan/bio")
async def bio_get(request: Request):
    plan_id, plan = _get_plan(request)
    if plan.waste_type != "Biosolids":
        return RedirectResponse("/plan/general", status_code=303)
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
    # Map routing step to URL
    url_map = {
        "pi_east": "/plan/pi-east",
        "pi_west": "/plan/pi-west",
        "pi": "/plan/pi",
    }
    dest = url_map.get(nxt, "/plan/pi")
    return _attach_cookie(RedirectResponse(dest, status_code=303), plan_id)


@app.get("/plan/afo")
async def afo_get(request: Request):
    plan_id, plan = _get_plan(request)
    if plan.waste_type not in ("Egg Operation", "Other AFO-CAFO Waste Plan"):
        return RedirectResponse("/plan/general", status_code=303)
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
    _apply_form(plan, await request.form(), AFO_FIELDS)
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
    plan_id, plan = _get_plan(request)
    if plan.waste_type not in ("Egg Operation", "Other AFO-CAFO Waste Plan"):
        return RedirectResponse("/plan/general", status_code=303)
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
    _apply_form(plan, await request.form(), ANALYSIS_FIELDS)
    if plan.effluent_source != "Other Effluent":
        plan.effluent_other = ""
    if plan.solids_source != "Other Solids":
        plan.solids_other = ""
    try:
        nxt = next_step(plan, "analysis")
    except RoutingError as exc:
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
    # Map routing step to URL
    url_map = {
        "pi_east": "/plan/pi-east",
        "pi_west": "/plan/pi-west",
        "pi": "/plan/pi",
    }
    dest = url_map.get(nxt, "/plan/pi")
    return _attach_cookie(RedirectResponse(dest, status_code=303), plan_id)


@app.get("/plan/pi")
async def pi_get(request: Request):
    plan_id, plan = _get_plan(request)
    region = pi_region(plan) or "east"
    current = {key: getattr(plan, f"pi_{key}") for key in FACTOR_ORDER}
    response = render(
        request,
        "pi.html",
        plan,
        step="pi",
        region=region,
        factors=FACTORS,
        factor_order=FACTOR_ORDER,
        current=current,
        error=None,
        result=None,
    )
    return _attach_cookie(response, plan_id)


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
            factors=FACTORS,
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
        factors=FACTORS,
        factor_order=FACTOR_ORDER,
        current=current,
        error=None,
        result=result,
    )
    return _attach_cookie(response, plan_id)


@app.get("/plan/pi-report")
async def pi_report_get(request: Request):
    plan_id, plan = _get_plan(request)
    response = render(
        request,
        "pi_report.html",
        plan,
        step="pi",
    )
    return _attach_cookie(response, plan_id)


@app.get("/plan/pi-west")
async def pi_west_get(request: Request):
    plan_id, plan = _get_plan(request)
    current = {f"pi_{key}": getattr(plan, f"pi_{key}", "") for key in FACTOR_ORDER}
    response = render(
        request,
        "pi_west.html",
        plan,
        step="pi",
        region="west",
        factors=FACTORS,
        factor_order=FACTOR_ORDER,
        current=current,
        error=None,
        result=None,
    )
    return _attach_cookie(response, plan_id)


@app.post("/plan/pi-west")
async def pi_west_post(request: Request):
    plan_id, plan = _get_plan(request)
    form = dict(await request.form())
    plan.pi_crop = str(form.get("pi_crop", "")).strip()
    plan.pi_lmu = str(form.get("pi_lmu", "")).strip()
    plan.pi_slope = str(form.get("pi_slope", "")).strip()
    selections = {key: str(form.get(key, "")).strip() for key in FACTOR_ORDER}
    for key, value in selections.items():
        setattr(plan, f"pi_{key}", value)
    current = selections
    try:
        result = score_phosphorus_index(selections, region="west")
    except ValueError as exc:
        response = render(
            request,
            "pi_west.html",
            plan,
            status_code=400,
            step="pi",
            region="west",
            factors=FACTORS,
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
        "pi_west.html",
        plan,
        step="pi",
        region="west",
        factors=FACTORS,
        factor_order=FACTOR_ORDER,
        current=current,
        error=None,
        result=result,
    )
    return _attach_cookie(response, plan_id)


@app.get("/plan/pi-east")
async def pi_east_get(request: Request):
    plan_id, plan = _get_plan(request)
    current = {f"pi_{key}": getattr(plan, f"pi_{key}", "") for key in FACTOR_ORDER}
    response = render(
        request,
        "pi_east.html",
        plan,
        step="pi",
        region="east",
        factors=FACTORS,
        factor_order=FACTOR_ORDER,
        current=current,
        error=None,
        result=None,
    )
    return _attach_cookie(response, plan_id)


@app.post("/plan/pi-east")
async def pi_east_post(request: Request):
    plan_id, plan = _get_plan(request)
    form = dict(await request.form())
    plan.pi_crop = str(form.get("pi_crop", "")).strip()
    plan.pi_lmu = str(form.get("pi_lmu", "")).strip()
    plan.pi_slope = str(form.get("pi_slope", "")).strip()
    selections = {key: str(form.get(key, "")).strip() for key in FACTOR_ORDER}
    for key, value in selections.items():
        setattr(plan, f"pi_{key}", value)
    current = selections
    try:
        result = score_phosphorus_index(selections, region="east")
    except ValueError as exc:
        response = render(
            request,
            "pi_east.html",
            plan,
            status_code=400,
            step="pi",
            region="east",
            factors=FACTORS,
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
        "pi_east.html",
        plan,
        step="pi",
        region="east",
        factors=FACTORS,
        factor_order=FACTOR_ORDER,
        current=current,
        error=None,
        result=result,
    )
    return _attach_cookie(response, plan_id)


@app.get("/plan/runoff")
async def runoff_get(request: Request):
    plan_id, plan = _get_plan(request)
    response = render(
        request,
        "runoff.html",
        plan,
        step="pi",
    )
    return _attach_cookie(response, plan_id)


@app.post("/plan/runoff")
async def runoff_post(request: Request):
    plan_id, plan = _get_plan(request)
    form = await request.form()
    # Store runoff values on plan if needed
    response = render(
        request,
        "runoff.html",
        plan,
        step="pi",
    )
    return _attach_cookie(response, plan_id)


@app.get("/plan/manure")
async def manure_get(request: Request):
    plan_id, plan = _get_plan(request)
    response = render(
        request,
        "manure.html",
        plan,
        step="manure",
        liquid=None,
        solid=None,
        gallons=None,
        error=None,
        kind=None,
    )
    return _attach_cookie(response, plan_id)


@app.post("/plan/manure")
async def manure_post(request: Request):
    plan_id, plan = _get_plan(request)
    form = dict(await request.form())
    error = None
    liquid = solid = gallons = None
    try:
        kind = form.get("kind")
        if kind == "effluent":
            liquid = effluent_nutrients(form.get("n"), form.get("p"), form.get("k"))
        elif kind == "solids":
            solid = solids_nutrients(
                form.get("n"), form.get("p"), form.get("k"), form.get("moisture")
            )
        elif kind == "gallons":
            gallons = gallons_from_acre_feet(form.get("acre_feet") or 0)
        elif kind == "moisture":
            gallons = moisture_from_dry_matter(form.get("dry_matter") or 0)
    except (TypeError, ValueError) as exc:
        error = str(exc)
    response = render(
        request,
        "manure.html",
        plan,
        step="manure",
        liquid=liquid,
        solid=solid,
        gallons=gallons,
        error=error,
        kind=form.get("kind"),
    )
    return _attach_cookie(response, plan_id)


@app.get("/plan/summary")
async def summary(request: Request):
    plan_id, plan = _get_plan(request)
    response = render(request, "summary.html", plan, step="summary")
    return _attach_cookie(response, plan_id)


@app.get("/discovery")
async def discovery(request: Request):
    plan_id, plan = _get_plan(request)
    response = render(request, "discovery.html", plan, step="welcome")
    return _attach_cookie(response, plan_id)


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
    plan_id, plan = _get_plan(request)
    try:
        fields = build_fields(plan.buffer_rows)
    except BufferError:
        fields = []
    response = render(
        request, "tceq_print.html", plan, step="welcome", area_totals=totals(fields)
    )
    return _attach_cookie(response, plan_id)


@app.get("/plan/save")
async def save_page(request: Request):
    plan_id, plan = _get_plan(request)
    response = render(request, "save.html", plan, step="welcome")
    return _attach_cookie(response, plan_id)


@app.get("/plan/save.json")
async def save_json(request: Request):
    plan_id, plan = _get_plan(request)
    name = plan.farm_name.replace(" ", "_") if plan.farm_name else "nmp_plan"
    response = JSONResponse(plan.to_dict())
    response.headers["Content-Disposition"] = f'attachment; filename="{name}.json"'
    _attach_cookie(response, plan_id)
    return response


@app.get("/sheet/{slug}")
async def sheet_stub(request: Request, slug: str):
    if slug not in SHEET_PAGES:
        raise HTTPException(status_code=404, detail="Unknown sheet")
    plan_id, plan = _get_plan(request)
    response = render(request, "sheet.html", plan, step="welcome", sheet=SHEET_PAGES[slug])
    return _attach_cookie(response, plan_id)

