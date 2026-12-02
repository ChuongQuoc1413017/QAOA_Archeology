body=open("_body.tex").read()
T1=r"""\begin{table}[t]
\caption{Usefulness criteria and rating rules. F = favourable to quantum computing, N = neutral or mixed (intermediate cases), U = unfavourable.}\label{tab:criteria}
\small
\begin{tabularx}{\textwidth}{@{}>{\raggedright\arraybackslash}p{2.3cm}>{\raggedright\arraybackslash}X>{\raggedright\arraybackslash}X>{\raggedright\arraybackslash}X@{}}
\toprule
Criterion & Question & F if\ldots & U if\ldots\\
\midrule
C1 Classical difficulty & Is the task hard for the best classical methods at archaeological sizes? & exact and approximate classical methods fail or are too slow at real sizes & exact or heuristic methods already solve real instances quickly\\
C2 Type of speed-up & What speed-up does the quantum approach offer over the best classical method? & super-quadratic, with theoretical support & heuristic, none, or slower than the best classical algorithm\\
C3 Resources & What machine and runtime would an advantage need? & feasible on near-term or modest fault-tolerant hardware in practical time & infeasible, or the advantage appears only at impractical runtimes\\
C4 Input and output cost & Is loading data and reading out the answer cheap? & small classical input, compact output & large datasets to encode, or very many repetitions to read out\\
C5 Archaeological payoff & Would a better answer change an interpretation or decision? & yes, directly & no, or only marginally\\
\botrule
\end{tabularx}
\end{table}"""
T2=r"""\begin{table}[t]
\caption{Published applications of quantum algorithms to archaeological and heritage problems (to November 2026).}\label{tab:studies}
\footnotesize
\begin{tabularx}{\textwidth}{@{}>{\raggedright\arraybackslash}p{2.2cm}>{\raggedright\arraybackslash}X>{\raggedright\arraybackslash}p{2.3cm}>{\raggedright\arraybackslash}p{1.8cm}>{\raggedright\arraybackslash}X@{}}
\toprule
Study & Task & Quantum method & Platform & Classical comparison\\
\midrule
\citet{guingo2026} & Artefact image classification & Quantum neural network & Not retrievable & Not retrievable (paywalled)\\
\citet{kayikci2026} & Vessel class of 949 sherds from 2 measurements & Quantum SVM, 2 qubits & Simulator, 1,024 shots & Decision tree 72.6\,\% vs quantum 52.1\,\% (majority class 48.9\,\%)\\
\citet{alvizmeza2026} & Lead-isotope provenance clustering & Fidelity kernel, 3 qubits & Simulator & Quantum best at one cluster number only; classical solution matches known provinces better\\
\citet{fan2026} & Heritage image and caption recognition & Hybrid quantum--classical network & Simulator & +0.7--1.0\,\% F1, single test split, no variance\\
\citet{chiatto2025} & Visitor routing at a site & QAOA & Simulator, simplified & No quantitative comparison\\
\citet{wang2026} & Heritage tourism matching & QAOA with quantum walk & Simulator & Beats simulated annealing, tabu search and a genetic algorithm; exact MILP beats it (1.7--2.2\,\% gap)\\
\citet{yu2023} & Relic material simulation & Unspecified & Conceptual & None\\
\citet{isea2026} & Aramaic polysemy & Variational quantum NLP, 10 qubits & Not stated & None\\
\botrule
\end{tabularx}
\end{table}"""
F1=r"""\begin{figure}[p]
\centering
\textbf{(a)}\\[2pt]
\includegraphics[width=\textwidth]{figures/fig1a_seriation.pdf}\\[6pt]
\textbf{(b)}\\[2pt]
\includegraphics[width=0.9\textwidth]{figures/fig1b_chemistry.pdf}\\[6pt]
\textbf{(c)}\\[2pt]
\includegraphics[width=\textwidth]{figures/fig1c_classification.pdf}
\caption{Evidence from the three case studies. \textbf{(a)} Case 1: time to the exact seriation optimum against the number of units $n$, for fault-tolerant Grover search (band: 1--100\,\textmu s per Toffoli) and for exact classical solvers on one core, for the path, linear and inertia objectives. Crosses mark the time heuristics need to reach the best-known inertia value on the nine datasets (vertical lines). \textbf{(b)} Case 2: number of determinants for exact configuration interaction (left; dashed line: largest exact calculation reported) and fault-tolerant QPE run time (right; line at 10\,\textmu s, band 1--100\,\textmu s per Toffoli) as the active space grows, for CuCl and [CuCl$_4$]$^{2-}$. \textbf{(c)} Case 3: balanced accuracy of classical and quantum-kernel classifiers on three archaeological tasks (bars: mean; lines: 10th--90th percentile of 50 test folds).}\label{fig:evidence}
\end{figure}"""
F2=r"""\begin{figure}[t]
\centering
\includegraphics[width=\textwidth]{figures/fig2_matrix.pdf}
\caption{Usefulness matrix. Ten pairings of an archaeological task with a quantum approach, rated favourable (F), neutral (N) or unfavourable (U) on criteria C1--C5, with the verdict reached by the rule in Section~\ref{sec:criteria}. Full reasons for each rating are in Online Resource~5.}\label{fig:matrix}
\end{figure}"""
F3=r"""\begin{figure}[t]
\centering
\begin{tikzpicture}[
  node distance=5mm and 8mm,
  q/.style={draw, rounded corners, fill=gray!8, align=center, text width=6.2cm, font=\small, minimum height=9mm},
  out/.style={draw, align=center, text width=4.6cm, font=\small, minimum height=8mm},
  good/.style={out, fill=green!12},
  bad/.style={out, fill=red!8},
  lab/.style={font=\scriptsize, midway},
  >={Stealth[length=2mm]}]
\node[draw, fill=gray!20, font=\small\bfseries, align=center, text width=6.2cm] (s) {An archaeological computing problem};
\node[q, below=of s] (q1) {Q1. Do classical methods (exact, heuristic or approximate) already give good enough answers at your size?};
\node[q, below=of q1] (q2) {Q2. Would a better answer change the interpretation or a conservation decision?};
\node[q, below=of q2] (q3) {Q3. Is there a known better-than-quadratic quantum speed-up for this problem class?};
\node[q, below=of q3] (q4) {Q4. Is the input small and classical (constants, integrals) rather than a large dataset?};
\node[q, below=of q4] (q5) {Q5. Does it need fault tolerance? (nearly always yes)};
\node[good, below=of q5] (ok) {Plausible long-term candidate: commission a resource estimate and compare with the best approximate classical method};
\node[bad, right=of q1] (x1) {Use classical methods};
\node[bad, right=of q2] (x2) {Use classical methods; improve the model or the data instead};
\node[bad, right=of q3] (x3) {Not useful in the foreseeable future: overheads swamp heuristic or quadratic gains};
\node[bad, right=of q4] (x4) {Data loading is likely to remove the advantage};
\node[bad, right=of q5] (x5) {Check the claim very carefully: no such case found here};
\draw[->] (s) -- (q1);
\draw[->] (q1) -- node[lab, right]{No} (q2);
\draw[->] (q2) -- node[lab, right]{Yes} (q3);
\draw[->] (q3) -- node[lab, right]{Yes (e.g.\ correlated electrons)} (q4);
\draw[->] (q4) -- node[lab, right]{Yes} (q5);
\draw[->] (q5) -- node[lab, right]{Yes} (ok);
\draw[->] (q1) -- node[lab, above]{Yes} (x1);
\draw[->] (q2) -- node[lab, above]{No} (x2);
\draw[->] (q3) -- node[lab, above]{No} (x3);
\draw[->] (q4) -- node[lab, above]{No} (x4);
\draw[->] (q5) -- node[lab, above]{No} (x5);
\end{tikzpicture}
\caption{Decision flowchart: ``Should I use a quantum computer for this archaeological problem?''}\label{fig:flowchart}
\end{figure}"""
B1=r"""\begin{center}
\fbox{\begin{minipage}{0.94\textwidth}
\textbf{Box 1. Checklist for a claimed quantum advantage in archaeology}
\begin{enumerate}
\item A majority-class or chance baseline.
\item Strong classical baselines tuned with the same budget as the quantum model.
\item For optimisation, the exact or best-known classical optimum.
\item Classical replacements of matching size for any quantum layer.
\item Repeated cross-validation or several seeds, with uncertainty and a significance test.
\item No tuning on the test set.
\item Finite shots and noise, or at least a stated shot budget.
\item Hardware or noise-model runs, or a resource estimate for scale.
\item A statement of whether the quantum part can be simulated classically.
\item Public code and data.
\end{enumerate}
\end{minipage}}
\end{center}"""
for ph,tx in [("TABLEONE",T1),("TABLETWO",T2),("FIGONE",F1),("FIGTWO",F2),("FIGTHREE",F3),("BOXONE",B1)]:
    assert body.count(ph)==1, ph; body=body.replace(ph,tx)
# cross-references
body=body.replace(r"\subsection{What ``useful'' means: five criteria}",r"\subsection{What ``useful'' means: five criteria}\label{sec:criteria}")
body=body.replace(r"\subsection{Rapid review}",r"\subsection{Rapid review}\label{sec:review}")
reps=[("(Section 3.1)",r"(Section~\ref{sec:review})"),("by the rule in Section 2.2",r"by the rule in Section~\ref{sec:criteria}"),
("(Table 1)",r"(Table~\ref{tab:criteria})"),("(Table 2)",r"(Table~\ref{tab:studies})"),
("(Fig. 1a)",r"(Fig.~\ref{fig:evidence}a)"),("(Fig. 1b)",r"(Fig.~\ref{fig:evidence}b)"),("(Fig. 1c)",r"(Fig.~\ref{fig:evidence}c)"),
("Figure 2 combines",r"Figure~\ref{fig:matrix} combines"),("(Fig. 3)",r"(Fig.~\ref{fig:flowchart})"),
("Table 1's",r"Table~\ref{tab:criteria}'s")]
for a,b in reps: body=body.replace(a,b)
import re
left=re.findall(r"(?:Table|Fig\.|Figure|Section) \d[\w.]*",body); print("unlinked refs:",left)
ABS=r"""Quantum computing has begun to appear in heritage research, but archaeologists have no way to judge whether a proposed application could ever outperform classical methods. This paper audits that question by combining a rapid review of published applications, three case studies with strong classical baselines, and a usefulness matrix that rates ten pairings of an archaeological task with a quantum approach on five criteria: classical difficulty, type of speed-up, resources, input and output cost, and archaeological payoff. The review found eight applied studies, seven of them from 2025--2026; all ran on simulators with 2--10 qubits, and none showed a controlled advantage. In Case~1, seriation, classical exact and heuristic solvers reached their solutions in seconds, QAOA produced no valid ordering at four assemblages on a hardware noise model, and fault-tolerant Grover search was never faster than dynamic programming; a better optimum also did not give a better chronology than correspondence analysis. In Case~3, quantum-kernel classification of pottery, glass and vessel-shape data was never significantly better than classical models and needed millions of circuit runs per fit. In Case~2, bronze-disease chemistry, near-term variational methods added nothing, but fault-tolerant phase estimation would reach active spaces beyond exact classical methods in hours to days on about 1,400--5,100 logical qubits. Only fault-tolerant simulation of correlated chemistry is rated conditionally useful, and its archaeological payoff is indirect. We give a decision flowchart and a reporting checklist for judging future claims."""
print("abstract words:",len(re.sub(r"\\\w+|[{}~]"," ",ABS).split()))
PRE=r"""%% Springer Nature LaTeX template (sn-jnl), Springer basic author-date style, for Archaeological and Anthropological Sciences.
%% Compile on Overleaf with pdfLaTeX. sn-jnl.cls and the bst files come from the Overleaf
%% "Springer Nature LaTeX Template" project (see README.txt).
\documentclass[pdflatex,sn-basic]{sn-jnl}

\usepackage{graphicx}
\usepackage{amsmath,amssymb}
\usepackage{booktabs}
\usepackage{array}
\usepackage{tabularx}
\usepackage{textcomp}
\usepackage{tikz}
\usetikzlibrary{positioning,arrows.meta}
\usepackage{xurl}

\providecommand{\botrule}{\bottomrule}
\providecommand{\tightlist}{\setlength{\itemsep}{0pt}\setlength{\parskip}{0pt}}

\begin{document}

\title[Usefulness of quantum algorithms for archaeology]{How useful are quantum algorithms for archaeology? A usefulness audit with three case studies}

\author*[1,2]{\fnm{Quoc Chuong} \sur{Nguyen}}\email{[ADD EMAIL]}

\affil*[1]{\orgdiv{Institute of Fundamental and Applied Sciences}, \orgname{Duy Tan University}, \orgaddress{\city{Ho Chi Minh City}, \postcode{700000}, \country{Vietnam}}}

\affil[2]{\orgdiv{Faculty of Natural Sciences}, \orgname{Duy Tan University}, \orgaddress{\city{Da Nang}, \postcode{550000}, \country{Vietnam}}}

\abstract{"""+ABS+r"""}

\keywords{quantum computing, seriation, archaeometry, machine learning, corrosion, method evaluation}

\maketitle

"""
POST=r"""

\backmatter

\bmhead{Supplementary information}
Online Resource 1: rapid-review protocol, search strings, record lists and full-text appraisal. Online Resources 2--4: executable notebooks for Cases 1--3 (datasets, methods, results, tests and resource estimates). Online Resource 5: usefulness-matrix notebook (criteria, verdict rule and all ten pairings with reasons). Online Resource 6: result tables (CSV).

\section*{Declarations}

\begin{itemize}
\item \textbf{Funding:} This research did not receive any specific grant from funding agencies in the public, commercial or not-for-profit sectors.
\item \textbf{Competing interests:} The author has no competing interests to declare.
\item \textbf{Data and code availability:} All code, notebooks and result tables are provided as Online Resources 1--6 and are deposited on Zenodo (\url{https://doi.org/10.5281/zenodo.[TO BE ADDED]}). The archaeological datasets are previously published (see Section~\ref{sec:review} and Online Resource~2).
\item \textbf{Author contributions:} Q.C.N. designed the study, carried out the analyses and wrote the manuscript.
\item \textbf{Use of AI tools:} An AI assistant (Claude, Anthropic) was used for literature screening, code development and drafting of the text. The author checked all analyses, results and references and takes full responsibility for the content.
\end{itemize}

\bibliography{references}

\end{document}
"""
open("main.tex","w").write(PRE+body+POST)
print("done")
