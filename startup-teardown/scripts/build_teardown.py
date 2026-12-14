#!/usr/bin/env python3
"""Validate teardown data files and render them into the HTML template.

Usage:
    python build_teardown.py company.json [more.json ...] -o teardown.html

Several data files produce one page with a switcher between them.
Exits with status 1 if any data file has errors; warnings never block the build.
"""
import argparse, html, json, re, sys
from urllib.parse import quote
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
TEMPLATE = HERE.parent / "assets" / "template.html"
TAGS = {"v", "u", "f", "b", "a"}
TAG_NAMES = {"v": "verified", "u": "unconfirmed", "f": "founder input", "b": "benchmark", "a": "analysis"}
KINDS = {"customers", "products", "software", "factory", "capital", "app", "funnel", "economics",
         "team", "marketplace", "data", "network", "stores"}
STATUSES = {"built", "progress", "assumed"}
UNIT_KEYS = {"price", "churn", "cac", "gm", "adds", "grow", "burn", "cash"}
UNIT_OPTIONAL = {"capex"}
RESERVED = {"settings", "sidebar", "customize", "upgrade", "downloads"}


def check(data, label):
    errors, warnings = [], []
    err, warn = errors.append, warnings.append
    for field in ("key", "name", "mode", "sources", "sheet", "layers"):
        if field not in data:
            err(f"missing top-level field '{field}'")
    if errors:
        return errors, warnings, Counter()
    key = data["key"]
    if not re.fullmatch(r"[a-z0-9][a-z0-9-]*", key) or key in RESERVED or key.startswith("comment-"):
        err(f"key '{key}' must be lowercase letters, digits and hyphens, and not a reserved word")
    if data["mode"] not in ("established", "early"):
        err("mode must be 'established' or 'early'")
    sources = data["sources"]
    for k, s in sources.items():
        for f in ("name", "date", "url"):
            if not s.get(f):
                err(f"source '{k}' is missing '{f}'")
        url = s.get("url", "")
        if url and not url.startswith(("http://", "https://")):
            err(f"source '{k}' url must start with http(s)://")
        if url and (re.search(r"\s", url) or not url.isascii()):
            s["url"] = quote(url, safe=":/?#[]@!$&'()*+,;=%~")
            warn(f"source '{k}' url had spaces or non-ASCII characters; encoded it. Check the link still works")
    used_sources, tags = set(), Counter()

    def claim(item, where):
        t = item.get("tag")
        if t not in TAGS:
            err(f"{where}: tag '{t}' is not one of {sorted(TAGS)}")
            return
        tags[t] += 1
        s = item.get("src")
        keys = s if isinstance(s, list) else [s] if s else []
        for k in keys:
            if k not in sources:
                err(f"{where}: src '{k}' is not in sources")
            used_sources.add(k)
        if not keys and t in ("v", "u", "b"):
            warn(f"{where}: {TAG_NAMES[t]} claim has no source")
        if t == "b" and item.get("fit") not in ("good", "partial", "poor"):
            warn(f"{where}: benchmark has no fit rating (good, partial or poor)")
        if t == "f" and keys:
            warn(f"{where}: founder input should not need a web source")

    rows = 0
    for gi, g in enumerate(data["sheet"]):
        for ri, r in enumerate(g.get("rows", [])):
            rows += 1
            if not r.get("label") or r.get("value") in (None, ""):
                err(f"sheet group {gi+1} row {ri+1}: needs label and value")
            if len(str(r.get("value", ""))) > 32:
                warn(f"sheet '{r.get('label')}': value is long ({len(str(r['value']))} chars); keep tearsheet values short")
            claim(r, f"sheet '{r.get('label')}'")
    if rows < 12:
        warn(f"tearsheet has only {rows} rows; aim for 16 to 30")

    layers = data["layers"]
    if not 3 <= len(layers) <= 7:
        err(f"{len(layers)} layers; use between 3 and 7")
    for li, L in enumerate(layers):
        name = L.get("name", f"layer {li+1}")
        if L.get("kind") not in KINDS:
            warn(f"layer '{name}': kind '{L.get('kind')}' unknown, will render as 'products'")
        status = L.get("status", "built")
        if status not in STATUSES:
            err(f"layer '{name}': status must be one of {sorted(STATUSES)}")
        if data["mode"] == "early" and "status" not in L:
            warn(f"layer '{name}': early-stage layers should set a status")
        if not L.get("facts"):
            err(f"layer '{name}': needs at least one fact")
        for fi, f in enumerate(L.get("facts", [])):
            if len(f.get("text", "")) > 320:
                warn(f"layer '{name}' fact {fi+1}: over 320 characters; split it")
            claim(f, f"layer '{name}' fact {fi+1}")

    for sec in ("comps", "rivals"):
        for r in (data.get(sec) or {}).get("rows", []):
            s = r.get("src")
            for k in (s if isinstance(s, list) else [s] if s else []):
                if k not in sources:
                    err(f"{sec} '{r.get('name')}': src '{k}' is not in sources")
                used_sources.add(k)
    comps = data.get("comps") or {}
    col_keys = {c.get("key") for c in comps.get("columns", [])}
    for r in comps.get("rows", []):
        name = r.get("name")
        if r.get("tag") not in TAGS:
            err(f"comps '{name}': every comparables row needs a tag; its weakest figure sets it")
        else:
            tags[r["tag"]] += 1
        if r.get("value") is not None and not r.get("revenue"):
            warn(f"comps '{name}': value without revenue, so no multiple is shown")
        if r.get("value") and r.get("tag") == "v" and not r.get("valueDate"):
            err(f"comps '{name}': a verified value needs a valueDate")
        for k in (r.get("metrics") or {}):
            if k not in col_keys:
                err(f"comps '{name}': metric '{k}' has no matching entry in comps.columns")
    R = data.get("returns")
    if R:
        for f in ("baseRevenue", "baseYear", "entryValue", "entryDate", "presets"):
            if f not in R:
                err(f"returns: missing '{f}'")
        if "base" not in R.get("presets", {}):
            err("returns: presets must include 'base'")
        lo = int(-(-R.get("entryDate", 0) // 1)) + 1
        for name, ps in R.get("presets", {}).items():
            g, m, d, y = ps.get("growth"), ps.get("multiple"), ps.get("dilution"), ps.get("exitYear")
            if not (isinstance(g, int) and 0 <= g <= 120):
                err(f"returns preset '{name}': growth must be a whole number from 0 to 120")
            if not (isinstance(m, (int, float)) and 1 <= m <= 30 and (m * 2) == int(m * 2)):
                err(f"returns preset '{name}': multiple must be 1 to 30 in steps of 0.5")
            if not (isinstance(d, int) and 0 <= d <= 50):
                err(f"returns preset '{name}': dilution must be a whole number from 0 to 50")
            if not (isinstance(y, int) and lo <= y <= lo + 9):
                err(f"returns preset '{name}': exitYear must be between {lo} and {lo + 9}")
    U = data.get("unit")
    if U:
        for which in ("plan", "bench"):
            if which in U:
                keys = set(U[which])
                if not UNIT_KEYS <= keys or keys - UNIT_KEYS - UNIT_OPTIONAL:
                    err(f"unit.{which}: needs {sorted(UNIT_KEYS)}, plus optional {sorted(UNIT_OPTIONAL)}")
        if "plan" not in U:
            err("unit: missing 'plan'")
    if data["mode"] == "early" and not data.get("interview"):
        warn("early-stage teardown has no interview log")
    labels = " ".join(r.get("label", "") for g in data["sheet"] for r in g.get("rows", []))
    if data["mode"] == "early" and not re.search(r"ceiling|pool|max(imum)? revenue", labels, re.I):
        warn("early-stage tearsheet has no market-ceiling row (customers × price); add one")
    if not data.get("gaps"):
        warn("no 'gaps' listed; say what could not be found or verified")

    unused = set(sources) - used_sources
    if unused:
        warn(f"sources never cited: {', '.join(sorted(unused))}")
    total = sum(tags.values()) or 1
    if data["mode"] == "established" and tags["v"] / total < 0.35:
        warn(f"only {tags['v']/total:.0%} of claims are verified; look for primary sources")
    if tags["a"] / total > 0.35:
        warn(f"{tags['a']/total:.0%} of claims are analysis; the teardown may be opinion-heavy")
    return errors, warnings, tags


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("data", nargs="+", help="teardown JSON file(s)")
    ap.add_argument("-o", "--out", required=True, help="output HTML path")
    a = ap.parse_args()

    payload, failed = [], False
    for p in a.data:
        try:
            d = json.loads(Path(p).read_text(encoding="utf-8"))
        except json.JSONDecodeError as e:
            print(f"✗ {p}: invalid JSON: {e}")
            failed = True
            continue
        errors, warnings, tags = check(d, p)
        total = sum(tags.values()) or 1
        mix = ", ".join(f"{TAG_NAMES[t]} {tags[t]/total:.0%}" for t in "vufba" if tags[t])
        print(f"{'✗' if errors else '✓'} {p}: {d.get('name')} ({d.get('mode')}), {sum(tags.values())} claims, {len(d.get('sources', {}))} sources")
        if mix:
            print(f"   evidence mix: {mix}")
        for e in errors:
            print(f"   error: {e}")
        for w in warnings:
            print(f"   warning: {w}")
        failed |= bool(errors)
        payload.append(d)
    keys = [d.get("key") for d in payload]
    if len(keys) != len(set(keys)):
        print("✗ two data files share the same key")
        failed = True
    if failed:
        print("Build stopped: fix the errors above.")
        sys.exit(1)

    names = " and ".join(d["name"] for d in payload)
    title = f"{payload[0]['name']}, taken apart — Startup Teardown" if len(payload) == 1 else f"Startup Teardown: {names}"
    search = (f"An interactive business teardown of {names}, built around a rotatable 3D exploded model of the business’s layers "
              "and a dense tearsheet of sourced key statistics tagged by confidence. Includes layer-by-layer facts, "
              "calculators, competitors or comparables, risks and an evidence-quality summary. Similar to an equity research note "
              "or an investor memo.")
    data_js = json.dumps(payload[0] if len(payload) == 1 else payload, ensure_ascii=False).replace("</", "<\\/")
    tpl = TEMPLATE.read_text(encoding="utf-8")
    out = (tpl.replace("__TITLE__", html.escape(title))
              .replace("__SEARCH__", html.escape(search[:590]))
              .replace("/*__TEARDOWN_DATA__*/null", data_js))
    Path(a.out).parent.mkdir(parents=True, exist_ok=True)
    Path(a.out).write_text(out, encoding="utf-8")
    print(f"Wrote {a.out} ({len(out)//1024} KB)")


if __name__ == "__main__":
    main()
