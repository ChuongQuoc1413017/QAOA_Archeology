HOW TO COMPILE ON OVERLEAF
==========================

This folder is self-contained: the Springer Nature class and bibliography style
are included, so no Overleaf template is needed.

1. In Overleaf choose New Project > Upload Project and upload a zip of this
   folder (or upload the files one by one, keeping the figures/ subfolder):
     main.tex
     references.bib
     sn-jnl.cls        (Springer Nature LaTeX template, v12)
     sn-basic.bst      (Springer basic author-date style, as AAS asks; NOT yet in this
                       folder: copy it from the Overleaf "Springer Nature LaTeX Template")
     figures/Fig1.pdf
     figures/Fig2.pdf
     figures/Fig3.pdf

2. In Menu, set "Main document" to main.tex and the compiler to pdfLaTeX
   (TeX Live 2023 or later). Click Recompile. Overleaf runs BibTeX automatically.

3. The class options are sn-basic (Springer basic author-date references, as
   Archaeological and Anthropological Sciences asks) and lineno (line numbers, as AAS asks).
   Figures are drawn at the 174 mm Springer width with 8 pt lettering and named Fig1-Fig3.
   Enter your ORCID (0000-0002-3260-9967) in the submission system as well.

NOTES
- Code and data are on GitHub: https://github.com/ChuongQuoc1413017/QAOA_Archeology
  (folder Layton). Make sure the repository is public before submission.
- Figures 1-3 are drawn by ../make_figures.py (Figures 1-2 from the result
  tables). No TikZ is used, so no extra LaTeX packages are needed.
- Figure 1 (three cases) fills one page and is placed on its own page ([p]).
- 8 references (books, chapters and theses) could not be checked against Crossref.
  Check them against a library catalogue: baxter1994, carlson2017, hodson1968,
  jackson1992, kendall1971, madsent1988, obrien1999, scott2002.
