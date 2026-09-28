# Discovery — 590 Organic NM Plan ver 5 Rev 8-1-14

Source file: `legacy/590_Organic_NM_Plan_ver_5_Rev8-1-14.xlsm`  
Welcome sheet title: **590 Organic Nutrient Management Plan V 5.0**, last revised 08/1/2014.

## Finding

**Do not transpile VBA into the calculation engine.** The 56 VBA modules are a 2005-era UI: unprotect workbook, unhide a sheet, `Goto` a cell, re-protect, print, or clear. Nutrient Management Standard 590 math is in **41,630 worksheet formulas**, dominated by `IF` (46,568) and `VLOOKUP` (18,140).

## VBA inventory (modules with real code)

| Module | Lines | Behavior |
| --- | ---: | --- |
| GoCmds | 1,375 | Navigation + required-cell checks + waste-type branching |
| PrintCmds | 1,484 | Print layouts for Tables 1–13 and plan covers |
| PI_Cmds | 722 | Clear PI inputs; copy EastTX/WestTX values into PI_Report |
| Protect_UnProtectCmds | 604 | Sheet protection |
| ProtectHide_* | 451 | Protect and hide |
| Hide_UnHideCmds | 444 | Visibility |
| ClearCmds | 392 | `clear_all`, Auto_Open (UI chrome only) |
| Module2 | 105 | Developer unprotect-all vs older `590-633_ver_4.0_1.xls` |
| Sheet*.cls | 8 each | Empty code-behind |

Recorded by jim.childers (June–August 2005); later edits by rick.leopold (2007).

## Planner path (`GoCmds`)

```
Welcome
  → General (B28 Type of Nutrient Plan required)     go_General_Next
  → Buffers
  → go_TypeWaste(B28)
        Dry Poultry  → LitterInfo
                         B13=Yes → BirdInfo → PI_Report
                         B13=No  → PI_Report
        Biosolids    → BioInfo (B5 required) → PI_Report
        else         → AFOInfo
                         F14 in {0,1} is a hard error
                         else AnalysisInfo (B4 required) → PI_Report
  → EastTX if General!H8 = ">25.0 inches" else WestTX
        H8 = VLOOKUP(county, General!F:G)
  → CIS (crops) → AWC if CIS!T5 ≥ 1 → AdjEff / AdjSolids
  → Tables → printed plan sheet
```

Printed plan sheet (`go_AdjSolids_CNMP` / `go_Tables_WastePlan`):

| Condition | Sheet |
| --- | --- |
| Dry Poultry + poultry operation Yes | ChickenPlan |
| Dry Poultry + poultry operation No | NP_CkPlan |
| Biosolids | BiosolidPlan |
| Egg Operation | WetPlan |
| Effluent Only | WetPlan |
| Solids Only | DryPlan |
| Both | WetDryPlan |
| * NP variants when AFOInfo!B5 = Yes | NP_EffPlan / NP_SolidsPlan / NP_BothPlan |

## Formula-heavy sheets (the engine backlog)

| Sheet | Formulas | Role |
| --- | ---: | --- |
| S | 16,816 | 590 standard / S_Crops linked values |
| Tables | 8,247 | CNMP output tables |
| AdjSolids | 4,189 | Solids rate adjustment vs P-Index / STP |
| ChickenPlan | 3,906 | Poultry CNMP tables 1–8 |
| AdjEff | 2,918 | Effluent rate adjustment |
| AWC | 1,204 | Available water capacity / irrigation |
| CIS | 1,133 | Crop Information Sheet |
| ActualAppl | 966 | Actual application tracking |
| Buffers | 740 | Setbacks; rainfall >25 in vs <25 in |
| EastTX / WestTX | 379 / 378 | Phosphorus Index UI |
| Manure | 47 | Lab % → lb/acre-in or lb/wet ton |

Visible at rest: Fixes, Welcome, General, Manure, Cover, Runoff, S, Tables, Entry_Summary.

## Phosphorus Index (ported)

EastTX places one `X` per factor. Points = East_PI weight × (1, 2, 4, 8). Classification (EastTX!D25):

- `< 12` Very Low - Low
- `≥ 12` Medium
- `≥ 23` High
- `≥ 32.1` Very High

WestTX scoring formulas currently reference **East_PI**, not West_PI (legacy quirk). Cached West_PI products match East_PI, so one table is Excel-accurate.

`Post_EastTX` / `Post_WestTX` only paste values into PI_Report after a confirm dialog.

## Manure conversions (ported)

See `engine/manure.py`. Constants from the sheet: N availability 0.80, P→P2O5 2.29, K→K2O 1.2, 62.43 lb/ft³, 7.48 gal/ft³, 27,154 gal/acre-inch.

## External link

The Fixes sheet tells planners to **Edit Links → Change Source** to their `S_Crops` file. Table 3 and the S sheet depend on that link. The web app must eventually replace it with an uploaded or versioned crop-nutrient table.

## Related workbook

`590-633_ver_4_0_5.xlsm` sits next to this file in Downloads (NRCS 590 + 633). Treat as a sibling tool, not this plan's engine.
