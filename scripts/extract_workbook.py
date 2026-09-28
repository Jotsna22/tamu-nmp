"""Re-extract VBA, formulas, and labels from the legacy .xlsm."""

from __future__ import annotations

import json
import re
import zipfile
import xml.etree.ElementTree as ET
from collections import Counter
from pathlib import Path

NS = {
    "m": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
}
REL_NS = "{http://schemas.openxmlformats.org/officeDocument/2006/relationships}"

ROOT = Path(__file__).resolve().parents[1]
DEFAULT_SRC = ROOT / "legacy" / "590_Organic_NM_Plan_ver_5_Rev8-1-14.xlsm"
OUT = ROOT / "legacy" / "extracted"


def shared_strings(zf: zipfile.ZipFile) -> list[str]:
    root = ET.fromstring(zf.read("xl/sharedStrings.xml"))
    strings = []
    for si in root.findall("m:si", NS):
        strings.append("".join(t.text or "" for t in si.findall(".//m:t", NS)))
    return strings


def sheet_list(zf: zipfile.ZipFile) -> list[dict]:
    wb = ET.fromstring(zf.read("xl/workbook.xml"))
    rels = ET.fromstring(zf.read("xl/_rels/workbook.xml.rels"))
    rid_to_target = {rel.get("Id"): rel.get("Target") for rel in rels}
    sheets = []
    for s in wb.findall("m:sheets/m:sheet", NS):
        target = rid_to_target[s.get(f"{REL_NS}id")]
        if not target.startswith("xl/"):
            target = "xl/" + target.lstrip("/")
        sheets.append(
            {
                "name": s.get("name"),
                "state": s.get("state") or "visible",
                "path": target,
            }
        )
    return sheets


def decode_cell(cell, strings: list[str]):
    t = cell.get("t")
    f = cell.find("m:f", NS)
    v = cell.find("m:v", NS)
    inline = cell.find("m:is", NS)
    formula = f.text if f is not None else None
    value = None
    if t == "s" and v is not None and v.text is not None:
        value = strings[int(v.text)]
    elif t == "inlineStr" and inline is not None:
        value = "".join(t.text or "" for t in inline.findall(".//m:t", NS))
    elif v is not None:
        value = v.text
    return formula, value


def extract(src: Path = DEFAULT_SRC) -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    func_re = re.compile(r"([A-Z][A-Z0-9.]+)\(")
    all_funcs = Counter()
    summary = []
    with zipfile.ZipFile(src) as zf:
        strings = shared_strings(zf)
        for sh in sheet_list(zf):
            root = ET.fromstring(zf.read(sh["path"]))
            formulas = []
            labels = []
            values_n = 0
            for cell in root.findall(".//m:c", NS):
                addr = cell.get("r")
                formula, value = decode_cell(cell, strings)
                if formula:
                    formulas.append({"addr": addr, "f": formula, "cached": value})
                    for fn in func_re.findall(formula.upper()):
                        all_funcs[fn] += 1
                elif value not in (None, ""):
                    values_n += 1
                    if isinstance(value, str) and len(value) > 1:
                        labels.append({"addr": addr, "v": value[:240]})
            summary.append(
                {
                    "sheet": sh["name"],
                    "hidden": sh["state"] != "visible",
                    "formula_count": len(formulas),
                    "value_count": values_n,
                    "sample_formulas": formulas[:10],
                }
            )
            if formulas:
                (OUT / f"formulas_{sh['name']}.json").write_text(
                    json.dumps(formulas, indent=2), encoding="utf-8"
                )
            (OUT / f"labels_{sh['name']}.json").write_text(
                json.dumps(labels, indent=2), encoding="utf-8"
            )
    (OUT / "sheet_summary.json").write_text(json.dumps(summary, indent=2), encoding="utf-8")
    (OUT / "excel_functions.json").write_text(
        json.dumps(all_funcs.most_common(), indent=2), encoding="utf-8"
    )
    print(f"Wrote {len(summary)} sheets to {OUT}")


if __name__ == "__main__":
    extract()
