"""Citation chasing and search update for the rapid review (added in revision).

1. Backward and forward citation chasing from the eight included studies (D1-D8): every work they cite
   (OpenAlex `referenced_works`) and every work that cites them (OpenAlex `cites:` filter).
2. Update search: the five OpenAlex queries logged in search_log/openalex.json re-run (all pages) on the date of
   running, so records added since the first search (2026-11-29) are seen.
Records already in the first search are removed. The remainder is written to search_log/chase_candidates.csv for
title screening (columns include_at_title and note are left empty for the screener).

Run:  python citation_chase.py
"""
import csv
import json
import os
import re
import time
import urllib.parse
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
LOG = os.path.join(HERE, "search_log")
UA = {"User-Agent": "lit-scan-client/0.1"}
INCLUDED = {  # rapid_review.md, section 3
    "D1": "10.1016/j.daach.2026.e00539", "D2": "10.2139/ssrn.6329483", "D3": "10.3390/quantum8030058",
    "D4": "10.1038/s40494-026-02419-5", "D5": "10.1109/qai63978.2025.00046", "D6": "10.1007/s10791-026-10791-w",
    "D7": "10.3233/faia230926", "D8": "10.59324/ejaset.2026.4(2).02",
}
SELECT = "id,doi,title,publication_year,type,primary_location"


def get(url):
    for attempt in range(3):
        try:
            return json.load(urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=60))
        except Exception:
            time.sleep(2 * (attempt + 1))
    return None


def short(oa_id):
    return oa_id.rsplit("/", 1)[-1]


def seen_ids():
    oa = json.load(open(os.path.join(LOG, "openalex.json")))
    return {short(r["id"]) for v in oa.values() for r in v["results"]}


def lookup_included():
    out = {}
    for code, doi in INCLUDED.items():
        w = get(f"https://api.openalex.org/works/doi:{urllib.parse.quote(doi, safe='/:.')}?select=id,title,referenced_works")
        out[code] = w
    return out


def main():
    seen = seen_ids()
    found = {}
    inc = lookup_included()
    inc_ids = {short(w["id"]) for w in inc.values() if w}
    for code, w in inc.items():
        if not w:
            print(code, "not found in OpenAlex")
            continue
        wid = short(w["id"])
        refs = [short(r) for r in w.get("referenced_works", [])]
        for i in range(0, len(refs), 50):
            chunk = "|".join(refs[i:i + 50])
            d = get("https://api.openalex.org/works?" + urllib.parse.urlencode(
                {"filter": "openalex_id:" + chunk, "per-page": 50, "select": SELECT}))
            for r in (d or {}).get("results", []):
                found.setdefault(short(r["id"]), (r, set()))[1].add(f"{code} backward")
        d = get("https://api.openalex.org/works?" + urllib.parse.urlencode(
            {"filter": "cites:" + wid, "per-page": 200, "select": SELECT}))
        for r in (d or {}).get("results", []):
            found.setdefault(short(r["id"]), (r, set()))[1].add(f"{code} forward")
        print(code, wid, "refs", len(refs), "cited_by", len((d or {}).get("results", [])))
    # search update: the queries actually run on 2026-11-29 (logged in openalex.json), all pages
    logged = json.load(open(os.path.join(LOG, "openalex.json")))
    for k, v in logged.items():
        page, n = 1, 0
        while True:   # page-number paging (cursor paging needs an API key)
            d = get("https://api.openalex.org/works?" + urllib.parse.urlencode(
                {"filter": "title_and_abstract.search:" + v["query"], "per-page": 200, "page": page,
                 "select": SELECT}))
            if not d:
                print("update", k, "request failed")
                break
            for r in d["results"]:
                found.setdefault(short(r["id"]), (r, set()))[1].add(f"update {k}")
            n += len(d["results"])
            if len(d["results"]) < 200:
                break
            page += 1
        print("update", k, "retrieved", n, "(first search:", v["count"], ")")
    rows = []
    for wid, (r, how) in found.items():
        if wid in seen or wid in inc_ids:
            continue
        src_name = ((r.get("primary_location") or {}).get("source") or {}).get("display_name")
        rows.append(dict(id=wid, year=r.get("publication_year"), title=r.get("title") or "", venue=src_name or "",
                         link=r.get("doi") or r["id"], found_by="; ".join(sorted(how)),
                         include_at_title="", note=""))
    rows.sort(key=lambda x: (x["found_by"], x["id"]))
    with open(os.path.join(LOG, "chase_candidates.csv"), "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys()) if rows else ["id"])
        w.writeheader()
        w.writerows(rows)
    print("new records to screen:", len(rows))


if __name__ == "__main__":
    main()
