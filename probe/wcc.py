#!/usr/bin/env python3
"""Comparability pilot over "What cities count" (joshgreenman1973.github.io/experiments/what-cities-count).

That page checks 43 cities against 84 measures and records, per cell, whether a city
publishes the measure and whether it meets a stated standard of detail and timeliness.
It does not ask whether two cities' figures measure the same thing. This pilot adds that
layer for five measures that have a UN Data Commons counterpart.

    python3 probe/wcc.py extract      # cache the page's embedded grid  -> probe/cache/wcc-grid.json
    python3 probe/wcc.py un           # national UN values per country  -> probe/cache/wcc-un.json
    python3 probe/wcc.py freshness    # Socrata/CKAN update metadata    -> probe/cache/wcc-freshness.json
    python3 probe/wcc.py population   # ACS for the US cities           -> probe/cache/wcc-population.json
    python3 probe/wcc.py build        # join with probe/wcc_grades.json -> docs/artifacts/wcc-pilot-*.{json,md}

Grades live in probe/wcc_grades.json and are written by hand: the comparability spec
(docs/spec.md) makes a grade a human judgment that no tool may compute. Everything this
script fills in -- boundary, update dates, population, the UN value -- is an INPUT to that
judgment, never a substitute for it.

Stdlib only.
"""

import datetime
import json
import pathlib
import re
import ssl
import sys
import urllib.error
import urllib.parse
import urllib.request

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "probe"))
CACHE = ROOT / "probe" / "cache"
ARTIFACTS = ROOT / "docs" / "artifacts"
GRADES = ROOT / "probe" / "wcc_grades.json"

PAGE = "https://joshgreenman1973.github.io/experiments/what-cities-count/"

# The five measures, each anchored to ONE comparison series with a UN counterpart.
# DCIDs were resolved through the MCP search_indicators tool on 2026-12-07, never guessed.
MEASURES = {
    "traffic_crashes": {
        "series": "Road traffic deaths per 100,000 residents, per year",
        "un_dcid": "undata/sdg/SH_STA_TRAF",
        "un_label": "SDG 3.6.1 road traffic death rate (WHO, modelled)",
    },
    "crime_incidents": {
        "series": "Victims of intentional homicide per 100,000 residents, per year",
        "un_dcid": "undata/sdg/VC_IHR_PSRC",
        "un_label": "SDG 16.1.1 intentional homicide rate (UNODC)",
    },
    "air_quality": {
        "series": "Annual mean PM2.5 concentration (µg/m³)",
        "un_dcid": "undata/sdg/EN_ATM_PM25.URBANIZATION--DOU_CITY",
        "un_label": "SDG 11.6.2 annual mean PM2.5 in cities (modelled)",
    },
    "births": {
        "series": "Births to women aged 15-19 per 1,000 women aged 15-19 (adolescent birth rate)",
        "un_dcid": "undata/unicef/MNCH_ABR.AGE--Y15T19",
        "un_label": "SDG 3.7.2 adolescent birth rate, ages 15-19 (UNICEF)",
    },
    "deaths": {
        "series": "Probability of dying aged 30-69 from cardiovascular disease, cancer, diabetes or chronic respiratory disease",
        "un_dcid": "undata/sdg/SH_DTH_NCOM.AGE--Y30T69",
        "un_label": "SDG 3.4.1 NCD mortality, ages 30-69 (WHO, %)",
    },
}

# His country names -> Data Commons place DCIDs (ISO 3166 alpha-3, the graph's own form).
COUNTRY = {
    "United States": "country/USA", "Canada": "country/CAN", "Argentina": "country/ARG",
    "Brazil": "country/BRA", "United Kingdom": "country/GBR", "France": "country/FRA",
    "Netherlands": "country/NLD", "Spain": "country/ESP", "Italy": "country/ITA",
    "Germany": "country/DEU", "Austria": "country/AUT", "Finland": "country/FIN",
    "South Africa": "country/ZAF", "Kenya": "country/KEN", "Singapore": "country/SGP",
    "China (Hong Kong SAR)": "country/HKG", "Taiwan": "country/TWN", "China": "country/CHN",
    "South Korea": "country/KOR", "Japan": "country/JPN", "Australia": "country/AUS",
}

# ACS place codes for his US cities. Same resolver and table as probe/census.py.
US_PLACES = {
    "nyc": ("36", "51000"), "chicago": ("17", "14000"), "los_angeles": ("06", "44000"),
    "san_francisco": ("06", "67000"), "seattle": ("53", "63000"), "boston": ("25", "07000"),
    "washington_dc": ("11", "50000"), "philadelphia": ("42", "60000"), "dallas": ("48", "19000"),
    "houston": ("48", "35000"), "miami": ("12", "45000"), "atlanta": ("13", "04000"),
    "phoenix": ("04", "55000"), "detroit": ("26", "22000"),
}


def _ctx():
    try:
        import certifi
        return ssl.create_default_context(cafile=certifi.where())
    except ImportError:
        return ssl.create_default_context()


def _get(url, timeout=20):
    req = urllib.request.Request(url, headers={"User-Agent": "undatacommons-nyc-probe/1.0"})
    with urllib.request.urlopen(req, timeout=timeout, context=_ctx()) as r:
        return r.read().decode("utf-8")


def _load(name):
    return json.loads((CACHE / name).read_text())


def _save(name, obj):
    CACHE.mkdir(exist_ok=True)
    (CACHE / name).write_text(json.dumps(obj, ensure_ascii=False, indent=1))
    print(f"wrote probe/cache/{name}")


# --- extract ---------------------------------------------------------------------------

def extract():
    html = _get(PAGE)
    start = html.index("const D = ") + len("const D = ")
    depth = 0
    for i, ch in enumerate(html[start:]):
        if ch == "{":
            depth += 1
        elif ch == "}":
            depth -= 1
            if depth == 0:
                grid = json.loads(html[start:start + i + 1])
                break
    else:
        raise SystemExit("could not find the end of the embedded data object")
    grid["_fetched"] = datetime.date.today().isoformat()
    grid["_source"] = PAGE
    _save("wcc-grid.json", grid)
    full = [c for c in grid["cities"] if not c.get("limited")]
    print(f"{len(grid['cats'])} measures, {len(grid['cities'])} cities ({len(full)} checked in full)")


# --- UN national values ----------------------------------------------------------------

def un():
    from undc import Client, UNDCError
    grid = _load("wcc-grid.json")
    client = Client()
    countries = sorted({c["country"] for c in grid["cities"] if not c.get("limited")})
    out = {}
    for m, spec in MEASURES.items():
        out[m] = {}
        for country in countries:
            place = COUNTRY.get(country)
            if not place:
                out[m][country] = {"status": "no place mapping"}
                continue
            try:
                res = client.get_observations(spec["un_dcid"], place)
            except UNDCError as exc:
                out[m][country] = {"status": "error", "detail": str(exc)[:200]}
                continue
            rows = (res.get("data") or {}).get("rows") or []
            # The response is columnar since the public launch: [entity, date, value].
            pts = sorted((str(r[1]), r[2]) for r in rows if r[0] == place)
            if not pts:
                out[m][country] = {"status": "no observations", "place": place}
                continue
            # sourceMetadata is ONE dict per response, as every other probe reads it
            # (launch_diff.py, mcp/server.py). Looping over it yields its keys and loses the source.
            src = res.get("sourceMetadata") or {}
            if not isinstance(src, dict):
                raise SystemExit(f"{m}/{country}: sourceMetadata is a {type(src).__name__}, expected a dict")
            out[m][country] = {
                "status": "ok", "place": place, "n": len(pts),
                "first": pts[0][0], "latest": pts[-1][0], "value": pts[-1][1],
                "provenance": src.get("provenanceUrl"), "import": src.get("importName"),
                "unit": src.get("unit"),
            }
            if not out[m][country]["provenance"]:
                print(f"  WARNING {m}/{country}: no provenanceUrl in sourceMetadata")
            print(f"  {m:16} {country:24} {out[m][country].get('latest')} {out[m][country].get('value')}")
    _save("wcc-un.json", out)


# --- measured update metadata ----------------------------------------------------------

SOCRATA_ID = re.compile(r"/([a-z0-9]{4}-[a-z0-9]{4})(?:[/?#.]|$)")


def _socrata(url):
    host = urllib.parse.urlparse(url).netloc
    m = SOCRATA_ID.search(url)
    if not m:
        return None
    meta = json.loads(_get(f"https://{host}/api/views/{m.group(1)}.json"))
    if meta.get("viewType") == "href":
        # A federated link to a file or layer hosted elsewhere: Socrata holds no rows,
        # so its dates describe the catalog entry, not the data.
        return {"platform": "socrata-link", "note": "catalog link to data hosted elsewhere; not measured"}
    ts =lambda s: datetime.datetime.fromtimestamp(s, datetime.timezone.utc).date().isoformat() if s else None
    return {
        "platform": "socrata",
        # rowsUpdatedAt moves only when the data change; viewLastModified moves on any
        # re-save. The gap between them is the bulk-touch problem tools/freshness.py
        # handles at catalog level, here for one dataset.
        "data_updated": ts(meta.get("rowsUpdatedAt")),
        "metadata_updated": ts(meta.get("viewLastModified")),
    }


def _ckan(url):
    p = urllib.parse.urlparse(url)
    m = re.search(r"/dataset/([^/?#]+)", p.path)
    if not m:
        return None
    base = f"{p.scheme}://{p.netloc}"
    prefix = p.path[: p.path.index("/dataset/")]
    api = f"{base}{prefix}/api/3/action/package_show?id={urllib.parse.quote(m.group(1))}"
    # "/dataset/" is in Opendatasoft, data.taipei and other portals' paths too: only an answer
    # shaped like CKAN's ({"success": true, "result": {...}}) counts as CKAN.
    try:
        body = json.loads(_get(api))
    except urllib.error.HTTPError as exc:
        if exc.code == 404:
            return {"error": "not a CKAN or Socrata portal (no package_show)", "kind": "unrecognised"}
        raise
    except json.JSONDecodeError:
        return {"error": "not a CKAN or Socrata portal (package_show is not JSON)", "kind": "unrecognised"}
    pkg = body.get("result") if isinstance(body, dict) and body.get("success") else None
    if not isinstance(pkg, dict):
        return {"error": "not a CKAN or Socrata portal (package_show answer is not CKAN's)", "kind": "unrecognised"}
    res_dates = [r.get("last_modified") or r.get("created") for r in pkg.get("resources") or []
                 if isinstance(r, dict)]
    res_dates = sorted(d for d in res_dates if d)
    return {
        "platform": "ckan",
        "data_updated": res_dates[-1][:10] if res_dates else None,
        "metadata_updated": (pkg.get("metadata_modified") or "")[:10] or None,
    }


def freshness():
    grid = _load("wcc-grid.json")
    out = {}
    for c in grid["cities"]:
        if c.get("limited"):
            continue
        for m in MEASURES:
            cell = c["cells"].get(m) or {}
            url = cell.get("url")
            if not url:
                continue
            key = f"{c['city_id']}/{m}"
            for fn in (_socrata, _ckan):
                try:
                    r = fn(url)
                except Exception as exc:  # a dead link is a result, not a crash
                    r = {"error": f"{type(exc).__name__}: {str(exc)[:120]}"}
                if r:
                    out[key] = r
                    print(f"  {key:32} {r}")
                    break
    _save("wcc-freshness.json", out)


# --- population ------------------------------------------------------------------------

def population():
    from census import population_for
    out = {}
    for city_id, (state, place) in US_PLACES.items():
        series, _gaps = population_for(state, place, [2024, 2023])
        latest = max((y for y, v in series.items() if v), default=None)
        out[city_id] = {
            "population": series.get(latest), "year": latest,
            "source": f"Census ACS 1-year B01003_001E, place {place} / state {state}",
        }
        print(f"  {city_id:14} {out[city_id]}")
    _save("wcc-population.json", out)


# --- build -----------------------------------------------------------------------------

GRADE_ORDER = ["DIRECT", "PROXY", "RANK-ONLY", "CONTEXT", "BLOCKED", "NO-SOURCE", "NO-SIGNAL"]
CHARTABLE = {"DIRECT", "PROXY"}


def build():
    grid = _load("wcc-grid.json")
    unv = _load("wcc-un.json")
    fresh = _load("wcc-freshness.json")
    pop = _load("wcc-population.json")
    graded = json.loads(GRADES.read_text())
    boundaries = graded["boundaries"]

    rows, missing = [], []
    for c in grid["cities"]:
        if c.get("limited"):
            continue
        cid = c["city_id"]
        for m in MEASURES:
            cell = c["cells"].get(m) or {}
            g = graded["grades"].get(m, {}).get(cid)
            if not g:
                missing.append(f"{cid}/{m}")
                continue
            u = unv.get(m, {}).get(c["country"], {})
            rows.append({
                "city_id": cid, "city": c["city"], "country": c["country"], "measure": m,
                "his_status": cell.get("s"), "his_grade": cell.get("g"),
                "dataset": cell.get("title"), "url": cell.get("url"),
                "his_updated": cell.get("updated"), "his_note": cell.get("why"),
                "grade": g["grade"], "basis": g["basis"], "reason": g["reason"],
                "boundary": boundaries.get(cid),
                "population": pop.get(cid),
                "measured": fresh.get(f"{cid}/{m}"),
                "un_national": u if u.get("status") == "ok" else {"status": u.get("status", "missing")},
            })
    if missing:
        raise SystemExit(f"{len(missing)} cells have no grade: {missing[:10]}")

    today = datetime.date.today().isoformat()
    summary = {}
    for m in MEASURES:
        mr = [r for r in rows if r["measure"] == m]
        full = [r for r in mr if r["his_grade"] == "full"]
        summary[m] = {
            "cities": len(mr),
            # NO-SOURCE means his cited dataset cannot produce the series, not that he found none.
            "cities_with_dataset": sum(bool(r["url"] or r["dataset"]) for r in mr),
            "by_grade": {g: sum(r["grade"] == g for r in mr) for g in GRADE_ORDER},
            "chartable": sum(r["grade"] in CHARTABLE for r in mr),
            "chartable_checked": sum(r["grade"] in CHARTABLE and r["basis"] == "checked" for r in mr),
            "his_full": len(full),
            "his_full_chartable": sum(r["grade"] in CHARTABLE for r in full),
            "his_not_full_chartable": sum(r["grade"] in CHARTABLE for r in mr if r["his_grade"] != "full"),
            "needs_check": sum(r["basis"] == "needs-check" for r in mr),
        }
    out = {
        "generated": today, "source": PAGE, "source_fetched": grid.get("_fetched"),
        "spec": "docs/spec.md (v0.1)", "measures": MEASURES, "summary": summary,
        "un_coverage": {m: {k: v.get("latest") if v.get("status") == "ok" else v.get("status")
                            for k, v in unv[m].items()} for m in MEASURES},
        "rows": rows,
    }
    ARTIFACTS.mkdir(exist_ok=True)
    (ARTIFACTS / f"wcc-pilot-{today}.json").write_text(json.dumps(out, ensure_ascii=False, indent=1))
    md = render_md(out, graded)
    (ARTIFACTS / f"wcc-pilot-{today}.md").write_text(md)
    (ARTIFACTS / "wcc-pilot-latest.md").write_text(md)
    print(f"wrote docs/artifacts/wcc-pilot-{today}.{{json,md}} and wcc-pilot-latest.md")
    for m, s in summary.items():
        print(f"  {m:16} {s}")


def _esc(s):
    return str(s or "").replace("|", "\\|").replace("\n", " ")


def render_md(out, graded):
    L = []
    L.append("---\nlayout: default\ntitle: Comparability pilot over What cities count\n---\n")
    L.append("# Comparability pilot: can the cities in *What cities count* be compared?\n")
    L.append(f"Generated {out['generated']} by `probe/wcc.py build` from "
             f"[What cities count]({out['source']}) (fetched {out['source_fetched']}) and the hand grades "
             "in `probe/wcc_grades.json`. Regenerate it; do not edit it by hand.\n")
    L.append(graded["intro"] + "\n")
    L.append("## Headline\n")
    L.append("| Measure | Comparison series | Cities with a dataset he found | Chartable (DIRECT or PROXY) | of which checked | Of his full-standard cities, chartable | Below his standard but chartable | Still to check |")
    L.append("|---|---|---|---|---|---|---|---|")
    for m, s in out["summary"].items():
        have = s["cities_with_dataset"]
        L.append(f"| {m} | {MEASURES[m]['series']} | {have} of {s['cities']} | {s['chartable']} | "
                 f"{s['chartable_checked']} | {s['his_full_chartable']} of {s['his_full']} | "
                 f"{s['his_not_full_chartable']} | {s['needs_check']} |")
    L.append("")
    L.append(graded["findings"] + "\n")
    L.append("## How to read a grade\n")
    L.append("Grades follow the [comparability spec](../spec/). **DIRECT** and **PROXY** can share an axis "
             "(PROXY with its difference stated). **CONTEXT** is a related measure that must not share an axis. "
             "**BLOCKED** names what stops the comparison. **NO-SOURCE** means the dataset he cites cannot "
             "produce the series. The **basis** column says how far each grade can be trusted: "
             "*checked* (the file or its documentation was read for this pilot), *from his notes* (graded from "
             "what his page records about the dataset), or *needs-check* (a specific fact is unknown and named in "
             "the reason). Against the UN every row is **tier 3**: a city against its whole country.\n")
    for m, spec in MEASURES.items():
        L.append(f"## {m}: {spec['series']}\n")
        L.append(f"UN counterpart: `{spec['un_dcid']}` — {spec['un_label']}. "
                 + graded["measure_notes"].get(m, "") + "\n")
        L.append("| City | His grade | Comparability | Basis | Why | Boundary of the data | Data updated (measured) | Population | UN national (latest) |")
        L.append("|---|---|---|---|---|---|---|---|---|")
        mr = sorted((r for r in out["rows"] if r["measure"] == m),
                    key=lambda r: (GRADE_ORDER.index(r["grade"]), r["city"]))
        for r in mr:
            meas = r["measured"] or {}
            if meas.get("data_updated"):
                upd = f"{meas['data_updated']} ({meas['platform']}; metadata {meas.get('metadata_updated')})"
            elif meas.get("error"):
                why = ("platform not recognised" if meas.get("kind") == "unrecognised"
                       else "portal API error")
                upd = (f"his record: {r['his_updated']} (not measured: {why})" if r["his_updated"]
                       else f"not measured: {why}")
            else:
                upd = f"his record: {r['his_updated']}" if r["his_updated"] else "—"
            p = r["population"]
            pop = f"{p['population']:,} ({p['year']} ACS)" if p and p.get("population") else "needed"
            u = r["un_national"]
            unc = f"{u['value']} ({u['latest']})" if u.get("status") == "ok" else u.get("status")
            ds = f"[{_esc(r['dataset'])[:60]}]({r['url']})" if r["url"] else _esc(r["dataset"]) or "—"
            L.append(f"| {_esc(r['city'])} | {r['his_grade'] or r['his_status']} | **{r['grade']}** | {r['basis']} | "
                     f"{_esc(r['reason'])} Dataset: {ds} | {_esc(r['boundary'])} | {upd} | {pop} | {unc} |")
        L.append("")
    L.append("## UN coverage of the countries in his set\n")
    L.append("Latest year with a national observation, or why there is none.\n")
    ms = list(MEASURES)
    L.append("| Country | " + " | ".join(ms) + " |")
    L.append("|---|" + "---|" * len(ms))
    for country in sorted(out["un_coverage"][ms[0]]):
        L.append(f"| {country} | " + " | ".join(str(out["un_coverage"][m].get(country)) for m in ms) + " |")
    L.append("")
    L.append("## Data older than its catalog date\n")
    L.append("Cells where the measured data date and the re-save date are more than six months apart. "
             "**Socrata rows are reliable**: `rowsUpdatedAt` moves only when rows change. **CKAN rows are weaker "
             "evidence**: a resource date is whatever the publisher recorded, and a resource that links to a file "
             "updated in place can look older than it is.\n")
    L.append("| City | Measure | Platform | Data last changed | Metadata last changed | Gap (days) |")
    L.append("|---|---|---|---|---|---|")
    gaps = []
    for r in out["rows"]:
        meas = r["measured"] or {}
        d, md = meas.get("data_updated"), meas.get("metadata_updated")
        if d and md:
            gap = (datetime.date.fromisoformat(md) - datetime.date.fromisoformat(d)).days
            if gap > 182:
                gaps.append((meas["platform"] != "socrata", -gap, r, meas, d, md))
    for _, neg, r, meas, d, md in sorted(gaps, key=lambda g: (g[0], g[1])):
        L.append(f"| {_esc(r['city'])} | {r['measure']} | {meas['platform']} | {d} | {md} | {-neg:,} |")
    L.append("")
    L.append(graded["method"] + "\n")
    return "\n".join(L)


if __name__ == "__main__":
    cmds = {"extract": extract, "un": un, "freshness": freshness, "population": population, "build": build}
    if len(sys.argv) != 2 or sys.argv[1] not in cmds:
        raise SystemExit(__doc__)
    cmds[sys.argv[1]]()
