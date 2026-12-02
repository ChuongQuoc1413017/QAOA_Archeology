HOW TO COMPILE ON OVERLEAF
==========================

1. In Overleaf choose New Project > Templates and open the official
   "Springer Nature LaTeX Template". Copy it to your account.
   It provides sn-jnl.cls and the bibliography styles (bst/ folder).

2. In that project, upload everything from this folder:
     main.tex
     references.bib
     figures/  (fig1a_seriation.pdf, fig1b_chemistry.pdf, fig1c_classification.pdf, fig2_matrix.pdf)
   You can delete the template's example file (sn-article.tex) and its sample bibliography.

3. In Menu, set "Main document" to main.tex and the compiler to pdfLaTeX. Then click Recompile.
   Overleaf runs BibTeX automatically.

4. Placeholders to fill in before submission:
     \email{[ADD EMAIL]}                     -> your institutional email
     zenodo.[TO BE ADDED]                    -> DOI of your Zenodo deposit

NOTES
- The class option "sn-basic" gives the Springer basic author-year style used by
  the Journal of Archaeological Method and Theory. If your template version puts the bst files in
  a subfolder and BibTeX reports "sn-basic.bst not found", copy bst/sn-basic.bst
  to the project root.
- Figure 3 (the decision flowchart) is drawn in TikZ inside main.tex. No image file is needed.
- Figure 1 is three stacked panels and is placed on its own page ([p]).
- 8 references (books, chapters and theses) could not be checked against Crossref.
  Check them against a library catalogue: baxter1994, carlson2017, hodson1968,
  jackson1992, kendall1971, madsent1988, obrien1999, scott2002.
