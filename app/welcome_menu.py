"""Welcome-sheet button map, matching xl/drawings/vmlDrawing3.vml."""

from __future__ import annotations

# href is a site route. ready=True means a working screen, not a stub.

UTILITY_BUTTONS = [
    {
        "label": "Instructions",
        "href": "/plan/instructions",
        "macro": "go_Instructions",
        "ready": True,
    },
    {
        "label": "Print All Entries for TCEQ",
        "href": "/plan/tceq-print",
        "macro": "PrintAllEntrySheets",
        "ready": True,
    },
    {
        "label": "CLEAR ALL DATA",
        "href": "/reset",
        "macro": "clear_all",
        "ready": True,
        "method": "post",
        "confirm": "Are you SURE that you want to CLEAR ALL DATA? Continue?",
    },
    {
        "label": "EXIT / SAVE",
        "href": "/?save=1",
        "macro": "Close_Program",
        "ready": True,
    },
    {
        "label": "Protect All Sheets",
        "href": "/?protected=1",
        "macro": "ProtectAllSheets",
        "ready": True,
    },
    {
        "label": "Shortcuts",
        "href": "/plan/shortcuts",
        "macro": "go_WelcomeShortcuts",
        "ready": True,
    },
]

SHORTCUT_GROUPS = [
    {
        "title": "Entry",
        "buttons": [
            {"label": "General", "href": "/plan/general", "macro": "go_General", "ready": True},
            {"label": "Application Areas", "href": "/plan/buffers", "macro": "go_Buffers", "ready": True},
        ],
    },
    {
        "title": "P Index",
        "buttons": [
            {"label": "East TX PI", "href": "/plan/pi-east", "macro": "go_EastTX", "ready": True},
            {"label": "West TX PI", "href": "/plan/pi-west", "macro": "go_WestTX", "ready": True},
            {"label": "Runoff", "href": "/plan/runoff", "macro": "go_Runoff", "ready": True},
            {"label": "PI Report", "href": "/plan/pi-report", "macro": "go_PI_Report", "ready": True},
        ],
    },
    {
        "title": "Crops & Rates",
        "buttons": [
            {"label": "Crops Information", "href": "/plan/crops", "macro": "go_CIS", "ready": True},
            {"label": "Available Water Capacity", "href": "/plan/awc", "macro": "go_AWC", "ready": True},
            {"label": "Adjust Effluent", "href": "/plan/adj-eff", "macro": "go_AdjEff", "ready": True},
            {"label": "Adjust Solids", "href": "/plan/adj-solids", "macro": "go_AdjSolids", "ready": True},
        ],
    },
    {
        "title": "Tables",
        "buttons": [
            {"label": "Tables", "href": "/plan/summary", "macro": "go_Tables", "ready": True},
            {"label": "Cover Page", "href": "/sheet/cover", "macro": "go_Cover", "ready": True},
            {"label": "Manure", "href": "/sheet/manure", "macro": "go_Manure", "ready": True},
            {"label": "S Database", "href": "/sheet/s", "macro": "go_S", "ready": True},
        ],
    },
    {
        "title": "Poultry",
        "buttons": [
            {"label": "Litter Information", "href": "/plan/litter", "macro": "go_LitterInfo", "ready": True},
            {"label": "Bird Information", "href": "/plan/birds", "macro": "go_BirdInfo", "ready": True},
            {"label": "Birds", "href": "/sheet/birds", "macro": "go_Birds", "ready": True},
            {"label": "Dry Chicken Plan", "href": "/sheet/chicken-plan", "macro": "go_ChickenPlan", "ready": True},
            {
                "label": "Egg Operation Chicken Plan",
                "href": "/sheet/egg-plan",
                "macro": "go_EggPlan",
                "ready": True,
            },
        ],
    },
    {
        "title": "Other Livestock",
        "buttons": [
            {
                "label": "Animal Information",
                "href": "/plan/afo",
                "macro": "go_Welcome_AFOInfo",
                "ready": True,
            },
            {
                "label": "Analysis Information",
                "href": "/plan/analysis",
                "macro": "go_Welcome_AnalysisInfo",
                "ready": True,
            },
            {"label": "Solids Plan", "href": "/sheet/dry-plan", "macro": "go_DryPlan", "ready": True},
            {"label": "Effluent Plan", "href": "/sheet/wet-plan", "macro": "go_WetPlan", "ready": True},
            {
                "label": "Solids and Effluent Plan",
                "href": "/sheet/wet-dry-plan",
                "macro": "go_WetDryPlan",
                "ready": True,
            },
        ],
    },
    {
        "title": "BioSolids",
        "buttons": [
            {
                "label": "BioSolids Information",
                "href": "/plan/bio",
                "macro": "go_BioInfo",
                "ready": True,
            },
            {"label": "Bio-Solid Plan", "href": "/sheet/biosolid-plan", "macro": "go_BiosolidPlan", "ready": True},
        ],
    },
    {
        "title": "Non Producers",
        "buttons": [
            {
                "label": "Non-Producer Solids Plan",
                "href": "/sheet/np-solids",
                "macro": "go_NP_SolidsPlan",
                "ready": True,
            },
            {
                "label": "Non-Producer Effluent Plan",
                "href": "/sheet/np-eff",
                "macro": "go_NP_EffPlan",
                "ready": True,
            },
            {
                "label": "Non-Producer Both Effluent & Solids Plan",
                "href": "/sheet/np-both",
                "macro": "go_NP_BothPlan",
                "ready": True,
            },
            {
                "label": "Non-Producer Dry Chicken Plan",
                "href": "/sheet/np-chicken",
                "macro": "go_NP_CkPlan",
                "ready": True,
            },
        ],
    },
]

SHORTCUT_TOP = SHORTCUT_GROUPS[:4]
SHORTCUT_BOTTOM = SHORTCUT_GROUPS[4:]

SHEET_PAGES = {
    "runoff": {
        "title": "Runoff",
        "excel": "Runoff",
        "blurb": "Lookup chart for runoff curve number and runoff class. Use it while filling the Phosphorus Index (East TX / West TX).",
    },
    "cis": {
        "title": "Crops Information (CIS)",
        "excel": "CIS",
        "blurb": "Soil test, crop, acres, and P-Index class for each field. This sheet is still being ported from 1,133 Excel formulas.",
    },
    "awc": {
        "title": "Available Water Capacity",
        "excel": "AWC",
        "blurb": "How much effluent a field can take without runoff. Opened after CIS when irrigation volume matters.",
    },
    "adj-eff": {
        "title": "Adjust Effluent",
        "excel": "AdjEff",
        "blurb": "Maximum and planned effluent rates per field. 2,918 formulas still in Excel.",
    },
    "adj-solids": {
        "title": "Adjust Solids",
        "excel": "AdjSolids",
        "blurb": "Maximum and planned solids rates per field, including leftover waste hauled off-site.",
    },
    "cover": {
        "title": "Cover Page",
        "excel": "Cover",
        "blurb": "Signature cover for the printed plan: owner, planner, plan type, expiration date.",
    },
    "manure": {
        "title": "Manure",
        "excel": "Manure",
        "blurb": "Converts litter, solids, effluent, and biosolids analysis percentages to lb nutrient per ton or per 1000 gallons.",
    },
    "actual-appl": {
        "title": "Document Actual Application",
        "excel": "ActualAppl",
        "blurb": "Record actual application and yield per field versus planned maximum rates; calculates applied N, P2O5, and K2O when an analysis is available.",
    },
    "s": {
        "title": "S Database",
        "excel": "S",
        "blurb": "NRCS 590 standard values and the optional S_Crops link. Relink from the Fixes sheet in Excel.",
    },
    "birds": {
        "title": "Birds",
        "excel": "Birds",
        "blurb": "Average Number of Birds Calculation Sheet for Broilers. Fed by Bird Information; used for CAFO bird counts.",
    },
    "chicken-plan": {
        "title": "Dry Chicken Plan",
        "excel": "ChickenPlan",
        "blurb": "Printed poultry CNMP tables. Destination when General!B28 is Dry Poultry and the farm is a poultry operation.",
    },
    "egg-plan": {
        "title": "Egg Operation Chicken Plan",
        "excel": "EggPlan",
        "blurb": "Printed plan for egg operations (wet/effluent path).",
    },
    "dry-plan": {
        "title": "Solids Plan",
        "excel": "DryPlan",
        "blurb": "Printed plan when only solids are applied (AnalysisInfo = Solids Only).",
    },
    "wet-plan": {
        "title": "Effluent Plan",
        "excel": "WetPlan",
        "blurb": "Printed plan when only effluent is applied.",
    },
    "wet-dry-plan": {
        "title": "Solids and Effluent Plan",
        "excel": "WetDryPlan",
        "blurb": "Printed plan when both effluent and solids are applied.",
    },
    "biosolid-plan": {
        "title": "Bio-Solid Plan",
        "excel": "BiosolidPlan",
        "blurb": "Printed plan for biosolids operations.",
    },
    "np-solids": {
        "title": "Non-Producer Solids Plan",
        "excel": "NP_SolidsPlan",
        "blurb": "Printed plan when you import solids from another producer.",
    },
    "np-eff": {
        "title": "Non-Producer Effluent Plan",
        "excel": "NP_EffPlan",
        "blurb": "Printed plan when you import effluent from another producer.",
    },
    "np-both": {
        "title": "Non-Producer Both Effluent & Solids Plan",
        "excel": "NP_BothPlan",
        "blurb": "Printed plan when you import both effluent and solids.",
    },
    "np-chicken": {
        "title": "Non-Producer Dry Chicken Plan",
        "excel": "NP_CkPlan",
        "blurb": "Printed poultry plan when litter is received and the farm is not a poultry operation.",
    },
    "general": {
        "title": "General",
        "excel": "General",
        "blurb": "Farm identity, county, and type of nutrient plan.",
    },
    "buffers": {
        "title": "Buffers",
        "excel": "Buffers",
        "blurb": "Setbacks from streams and neighbors so application acres are correct.",
    },
}
