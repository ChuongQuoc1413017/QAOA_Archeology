"""Build the Electronic Supplementary Material (Online Resources 1-7) for the Archaeological and Anthropological Sciences submission.

The journal asks that each supplementary file state the article title, journal name, author names, and the affiliation and
e-mail address of the corresponding author, and that files be named ESM_1, ESM_2, ... in the order cited.

  ESM_1.pdf    Online Resource 1: review protocol, search strings, screening decisions, appraisal
  ESM_2.ipynb  Online Resource 2: Case 1 notebook (seriation)
  ESM_3.ipynb  Online Resource 3: Case 2 notebook (copper-chloride models), with the computational details
  ESM_4.ipynb  Online Resource 4: Case 3 notebook (classification)
  ESM_5.ipynb  Online Resource 5: usefulness-matrix notebook
  ESM_6.zip    Online Resource 6: result tables (CSV)
  ESM_7.csv    Online Resource 7: site coordinates (from ../site_coordinates/site_coordinates.csv)

Run from this folder:  python build_supplement.py   (needs Google Chrome for the PDF; writes ./supplement/)
"""
import csv
import html
import io
import json
import os
import shutil
import subprocess
import zipfile
from pathlib import Path

import markdown
import nbformat
import pandas as pd

HERE = Path(__file__).resolve().parent
LAYTON = HERE.parent
OUT = HERE / "supplement"
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"

TITLE = "How useful are quantum algorithms for archaeology? Three benchmarked case studies and a usefulness audit"
JOURNAL = "Archaeological and Anthropological Sciences"
AUTHOR = "Quoc Chuong Nguyen"
AFFIL = ("Institute of Fundamental and Applied Sciences, Duy Tan University, Ho Chi Minh City 700000, Vietnam; "
         "Faculty of Natural Sciences, Duy Tan University, Da Nang 550000, Vietnam")
EMAIL = "nguyenquocchuong2@duytan.edu.vn"


def header(resource, caption):
    return (f"**Online Resource {resource}.** {caption}\n\n"
            f"Article: *{TITLE}*  \n"
            f"Journal: *{JOURNAL}*  \n"
            f"Author: {AUTHOR}  \n"
            f"Affiliation: {AFFIL}  \n"
            f"Corresponding author e-mail: {EMAIL}\n")


# ---------------------------------------------------------------------------------------------------------- ESM_1
def csv_table(path, cols, rename=None, where=None):
    df = pd.read_csv(path)
    if where is not None:
        df = df[where(df)]
    df = df[cols].fillna("")
    if rename:
        df = df.rename(columns=rename)
    return df.to_html(index=False, escape=True, border=0)


def esm1():
    lit = LAYTON / "lit_scan"
    logged = json.load(open(lit / "search_log" / "openalex.json"))
    queries = "\n".join(f"<li><b>{html.escape(k)}</b> ({v['count']} hits): <code>{html.escape(v['query'])}</code></li>"
                        for k, v in logged.items())
    arx = json.load(open(lit / "search_log" / "arxiv.json"))
    arxq = "\n".join(f"<li><b>{html.escape(k)}</b> ({v['total']} hits): <code>{html.escape(v['q'])}</code></li>"
                     for k, v in arx.items())
    md = markdown.Markdown(extensions=["tables", "fenced_code"])
    parts = [md.convert(header(1, "Rapid-review protocol, search strings, screening decisions and appraisal of the "
                                  "included studies."))]
    parts.append("<h1>1. Search strings</h1><h2>OpenAlex (title and abstract), 29 November 2026</h2><ul>" + queries +
                 "</ul><h2>arXiv API</h2><ul>" + arxq + "</ul>")
    for f, h in (("rapid_review.md", "2. Rapid review: protocol, screening flow and included studies"),
                 ("fulltext_appraisal.md", "3. Full-text appraisal of the four studies with quantitative claims"),
                 ("appraisal_table.md", "4. Appraisal of all included studies on six criteria")):
        md.reset()
        parts.append(f"<h1>{h}</h1>" + md.convert(open(lit / f).read()))
    parts.append("<h1>5. Check on title screening: random 20 % sample of title-excluded records (seed 20261202)</h1>"
                 "<p>The author re-screened every record by hand (column 'author'); a separate AI-assisted pass is "
                 "shown for comparison (column 'AI'), with its notes. Y = would go on to abstract screening.</p>" +
                 csv_table(lit / "rescreen_sample.csv",
                           ["id", "year", "title", "author_decision (Y/N)", "ai_second_pass (Y/N)", "ai_note"],
                           {"author_decision (Y/N)": "author", "ai_second_pass (Y/N)": "AI", "ai_note": "AI note"}))
    parts.append("<h1>6. Citation chasing and search update (2 December 2026): records screened</h1>"
                 "<p>All 232 new records with the title-screening decision. Records found by backward (references) or "
                 "forward (citing works) chasing from the included studies D1-D9, or by the re-run searches.</p>" +
                 csv_table(lit / "search_log" / "chase_candidates.csv",
                           ["id", "year", "title", "found_by", "include_at_title", "note"],
                           {"include_at_title": "to abstract"}))
    css = ("body{font-family:Helvetica,Arial,sans-serif;font-size:9.5pt;line-height:1.35;margin:0}"
           "h1{font-size:13pt;margin-top:18pt;border-bottom:1px solid #999}h2{font-size:11pt}h3{font-size:10pt}"
           "table{border-collapse:collapse;width:100%;font-size:8pt;margin:6pt 0}"
           "td,th{border:1px solid #bbb;padding:2pt 4pt;vertical-align:top;text-align:left}"
           "th{background:#eee}code{font-size:7.5pt;word-break:break-all}"
           "@page{size:A4;margin:16mm}")
    doc = f"<!doctype html><html><head><meta charset='utf-8'><style>{css}</style></head><body>{''.join(parts)}</body></html>"
    tmp = OUT / "_esm1.html"
    tmp.write_text(doc, encoding="utf-8")
    subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--no-pdf-header-footer",
                    f"--print-to-pdf={OUT / 'ESM_1.pdf'}", tmp.as_uri()], check=True,
                   stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    tmp.unlink()


# ---------------------------------------------------------------------------------------------------------- ESM_2-5
CASE2_DETAILS = """## Computational details for Case 2 (referred to in Section 3.3 of the article)

**Software.** PySCF 2.15.0 for Hartree-Fock, CCSD(T), CASCI and selected configuration interaction (SCI); PennyLane for
the Jordan-Wigner mapping, VQE and the double-factorisation resource estimates.

**CuCl.** Closed-shell singlet, restricted Hartree-Fock (RHF). Bond scan at Cu-Cl = 1.85, 2.05, 2.3, 2.6, 3.0, 3.5 and
4.5 Å in the def2-SVP basis. The scan is a generic test of multireference character, not a step in bronze disease.
VQE active spaces: CAS(4,4) (8 qubits) and CAS(6,6) (12 qubits), def2-SVP, unitary-coupled-cluster-type ansatz with all
single and double excitations, noiseless simulation. Resource estimates at Cu-Cl = 2.05 Å (near the gas-phase
equilibrium) in def2-TZVP, active spaces CAS(10,10), (14,14), (20,20), (30,30), (30,40) and (30,60).

**[CuCl4]2-.** Charge -2, doublet (one unpaired electron), restricted open-shell Hartree-Fock (ROHF), def2-SVP. D2d
geometry: Cu-Cl = 2.25 Å, flattened by 30° from the tetrahedron towards the square plane. Active spaces CAS(13,9),
(21,13), (33,17), (33,25), (33,35) and (33,50). CAS(33,17) has a single hole, hence its small determinant count.

**Active-space construction.** Canonical (RHF or ROHF) orbitals taken symmetrically around the Fermi level (PySCF CASCI
default); no automated orbital selection (such as AVAS) was used.

**QPE resource estimates.** Double factorisation to chemical accuracy (1.6 mHa); surface code with physical error rate
1e-3 and a 1 % total failure budget; Toffoli times of 1, 10 and 100 µs, as in Case 1. Results:
`case2_chemistry/results/resource_estimate.csv` (also in Online Resource 6).

**Approximate classical benchmark (SCI).** PySCF selected CI with the selection cut-off tightened from 1e-3 to 3e-4 and
1e-4, compared with exact CASCI where feasible (script `case2_chemistry/approx_benchmark.py`). The table below is read
from `results/approx_benchmark.csv`. For [CuCl4]2- CAS(33,25) (2.2e12 determinants), SCI gave -3476.329765 Ha at 1e-3
(83 s) and -3476.331417 Ha at 3e-4 (582 s), a change of 1.65 mHa, so it was not yet converged to chemical accuracy; the
1e-4 run exceeded the 50-minute limit. DMRG was not run.
"""


def sci_table_md():
    p = LAYTON / "case2_chemistry" / "results" / "approx_benchmark.csv"
    d = pd.read_csv(p)
    rows = ["| System | CAS | Determinants | Cut-off | SCI energy (Ha) | Time (s) | Error vs exact (mHa) | Change from previous cut-off (mHa) |",
            "|---|---|---|---|---|---|---|---|"]
    for _, r in d.iterrows():
        err = "" if pd.isna(r.error_vs_exact) else f"{1e3 * r.error_vs_exact:+.3f}"
        ch = "" if pd.isna(r.change_from_previous_cutoff) else f"{1e3 * r.change_from_previous_cutoff:+.3f}"
        rows.append(f"| {r.system} | ({int(r.n_electrons)},{int(r.n_orbitals)}) | {r.determinants:.2e} | {r.cutoff:g} | "
                    f"{r.energy:.6f} | {r.seconds:.1f} | {err} | {ch} |")
    return "\n".join(rows)


NOTEBOOKS = [
    (2, "1_case1_seriation_detailed.ipynb", "Case 1 notebook: seriation by quantum optimisation (datasets, methods, "
                                             "results, reference-order groups, tests and resource estimates)."),
    (3, "2_case2_chemistry_detailed.ipynb", "Case 2 notebook: copper-chloride models relevant to bronze corrosion "
                                             "(computational details, classical references, VQE, QPE resource "
                                             "estimates and the selected-CI benchmark)."),
    (4, "3_case3_qml_detailed.ipynb", "Case 3 notebook: classifying finds with a quantum kernel (nested "
                                       "cross-validation, confidence intervals, sensitivity and cost)."),
    (5, "4_usefulness_matrix_detailed.ipynb", "Usefulness matrix: criteria, two-part verdict rule, ratings with "
                                               "reasons for all ten pairings, and robustness counts."),
]


def esm_notebooks():
    src = LAYTON / "notebooks" / "detailed"
    for n, fname, caption in NOTEBOOKS:
        nb = nbformat.read(src / fname, as_version=4)
        cells = [nbformat.v4.new_markdown_cell(header(n, caption) +
                                               "\nRepository: https://github.com/ChuongQuoc1413017/QAOA_Archeology "
                                               "(folder `Layton`). The notebook runs from `Layton/notebooks/detailed/` "
                                               "in that repository.")]
        if n == 3:
            cells.append(nbformat.v4.new_markdown_cell(CASE2_DETAILS + "\n" + sci_table_md()))
        nb.cells = cells + nb.cells
        nbformat.write(nb, OUT / f"ESM_{n}.ipynb")


# ---------------------------------------------------------------------------------------------------------- ESM_6
def esm6():
    tables = sorted(p for d in ("case1_resource_estimate", "case2_chemistry", "case3_qml", "usefulness_matrix")
                    for p in (LAYTON / d).rglob("*.csv") if ".venv" not in p.parts)
    readme = header(6, "Result tables (CSV) behind every number in the article.").replace("**", "").replace("*", "")
    readme += "\nFiles (path in the repository folder Layton/):\n" + "\n".join(
        f"  {p.relative_to(LAYTON)}" for p in tables) + "\n"
    with zipfile.ZipFile(OUT / "ESM_6.zip", "w", zipfile.ZIP_DEFLATED) as z:
        z.writestr("README.txt", readme)
        for p in tables:
            z.write(p, str(p.relative_to(LAYTON)))


def main():
    if OUT.exists():
        shutil.rmtree(OUT)
    OUT.mkdir()
    esm1()
    esm_notebooks()
    esm6()
    build_esm7()
    for p in sorted(OUT.iterdir()):
        print(f"{p.name:12s} {p.stat().st_size / 1024:8.1f} KB")


# ---------------------------------------------------------------------------------------------------------- ESM_7
def build_esm7():
    src = LAYTON / "site_coordinates" / "site_coordinates.csv"
    head = [f"# Online Resource 7. Locations of the sites whose data are analysed (degrees, minutes, seconds)",
            f"# Article: {TITLE}", f"# Journal: {JOURNAL}", f"# Author: {AUTHOR}",
            f"# Affiliation: {AFFIL}", f"# Corresponding author e-mail: {EMAIL}"]
    (OUT / "ESM_7.csv").write_text("\n".join(head) + "\n" + src.read_text(encoding="utf-8"), encoding="utf-8")


if __name__ == "__main__":
    main()
