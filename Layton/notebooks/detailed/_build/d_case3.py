import sys, os
sys.path.insert(0, os.path.dirname(__file__))
import nbformat as nbf
from d_common import new, md, code, SETUP

nb = new()
md(nb, r'''
# Case 3 in detail · Classification: can quantum machine learning sort archaeological finds better?

This is the long, step-by-step version of Case 3 of the *usefulness audit*. It explains:

1. **the archaeological problem**: assigning finds to a source, a workshop or a type;
2. **the data**: three real datasets (pottery chemistry, glass chemistry, vessel shape), shown in full detail;
3. **the computational problem**: supervised classification, and how to score it honestly;
4. **the classical methods** used as baselines;
5. **the role of quantum computing**: how a sample becomes a quantum state, and what the "quantum kernel" is;
6. **the benchmark protocol**, built to avoid the mistakes found in the published studies;
7. **the results**, the cost on real hardware, and the **usefulness verdict**.

Quantum machine learning (QML) is the most common kind of "quantum archaeology" in the literature (rapid-review
studies D1–D4). This case tests it under fair conditions.

| What you need | Where it comes from |
|---|---|
| datasets | R package *archdata* 1.2-1, from CRAN with checked SHA-256 hash (via `qseriate.data.read_rda`) |
| quantum-kernel simulator | `../../case3_qml/qkernel.py` (checked against PennyLane) |
| full benchmark results | `../../case3_qml/results/` (from `benchmark.py`, about 1 hour of CPU) |
''')
code(nb, SETUP + r'''
CASE = os.path.join(LAYTON, "case3_qml"); RES = os.path.join(CASE, "results")
sys.path.insert(0, CASE); sys.path.insert(0, PROJECT)
from qseriate.data import read_rda
from qkernel import kernel, states, check_against_pennylane
from benchmark import load_tasks, Prep
from sklearn.decomposition import PCA
from sklearn.preprocessing import StandardScaler
tasks = load_tasks()
''')

# ------------------------------------------------------------- 1
md(nb, r'''
## 1 · The archaeological problem

Much of archaeological science is about **assigning finds to groups**:
* **Provenance**: which clay source, kiln or furnace did this sherd or glass fragment come from? The answer shows
  trade and exchange routes.
* **Typology**: which vessel form or type does this object belong to? The answer helps with dating and function.

The usual method is to measure each object (chemical composition by XRF or ICP, or shape by landmarks), then
group the measurements with statistics: principal components, discriminant analysis, clustering. When some objects
already have known groups, it becomes **supervised classification**: learn from labelled objects, then predict the
group of new ones.

**What a better classifier would change.** If a quantum model sorted finds more accurately, more sherds would be
assigned to the right source, and trade networks would be mapped more reliably. So the test is simple: is it more
accurate than the classical methods, under equal conditions?
''')

# ------------------------------------------------------------- 2
md(nb, r'''
## 2 · The data

All three datasets are classic teaching and research datasets from the R package *archdata* (Carlson 2017). They
were chosen to cover the two kinds of measurement used in archaeology (composition and shape) and three levels of
difficulty.

### 2.1 Romano-British pottery: chemistry → production region

**Tubb, Parker & Nickless (1980).** 48 sherds from kilns in three regions of Roman Britain. For each sherd, nine
oxide percentages were measured by atomic absorption spectrometry. **Task:** predict the region from the oxides.
''')
code(nb, r'''
pot = read_rda("archdata", "RBPottery")
display(pot.head(8))
print("Columns: ID = sherd code; Kiln = kiln site; Region = production region (the label); then 9 oxides in weight %.")
print("\nSherds per region:"); print(pot.Region.value_counts().to_string())
print("\nSherds per kiln:"); print(pot.groupby(["Region", "Kiln"], observed=True).size().to_string())
''')
code(nb, r'''
ox = ["Al2O3", "Fe2O3", "MgO", "CaO", "Na2O", "K2O", "TiO2", "MnO", "BaO"]
display(pot.groupby("Region", observed=True)[ox].mean().round(2).style.background_gradient(cmap="Blues", axis=0)
        .set_caption("Mean oxide composition (weight %) by region"))
''')
md(nb, r'''
The regions differ clearly. The Welsh sherds (Llanedeyrn and Caldicot kilns) are high in MgO and K₂O and low in
Al₂O₃. The New Forest sherds have almost no Fe₂O₃, MgO or CaO. The Gloucester sherds have the most CaO and Na₂O. **This is an easy task**, which makes it a sanity check.

### 2.2 Romano-British waste glass: chemistry → furnace site

**Jackson (1992)**, waste glass from two Romano-British glassworking sites, Leicester and Mancetter. For each
fragment, eleven elements (as oxides, weight %) were measured. **Task:** predict the site.
''')
code(nb, r'''
gl = read_rda("archdata", "RBGlass1")
display(gl.head(6))
print("Fragments per site:"); print(gl.Site.value_counts().to_string())
el = ["Al", "Fe", "Mg", "Ca", "Na", "K", "Ti", "P", "Mn", "Sb", "Pb"]
display(gl.groupby("Site", observed=True)[el].mean().round(3).style.background_gradient(cmap="Blues", axis=0)
        .set_caption("Mean composition by site"))
''')
md(nb, r'''
Both sites used soda–lime–silica glass, so the differences are small: Leicester has more antimony (Sb, a
decolouriser) and iron, Mancetter more manganese and calcium.
**This task is moderately hard.**

### 2.3 Neolithic TRB vessels: shape → vessel form

**Madsen (1988)**, Funnel Beaker (TRB) pottery from Denmark. For each vessel, eight landmark points (A–H) were taken
on the profile, each as an (x, y) coordinate, giving 16 numbers. **Task:** predict the vessel form (funnel beaker,
bowl or flask) from the shape alone. This is the same kind of task as the Perge pottery preprint (rapid-review
study D2).
''')
code(nb, r'''
trb = read_rda("archdata", "TRBPottery")
display(trb.head(6))
print("Vessels per form:"); print(trb.Form.value_counts().to_string())
fig, axes = plt.subplots(1, 3, figsize=(12, 3.6), sharex=True, sharey=True)
for ax, (form, g) in zip(axes, trb.groupby("Form", observed=True)):
    for _, r in g.head(12).iterrows():
        xs = [r[f"{c}X"] for c in "ABCDEFGH"]; ys = [r[f"{c}Y"] for c in "ABCDEFGH"]
        ax.plot(xs, ys, "-o", ms=2, lw=.8, alpha=.6)
    ax.set_title(f"{form} (first 12 of {len(g)})", fontsize=9); ax.set_aspect("equal")
fig.suptitle("Landmark profiles A–H of TRB vessels, by form", fontsize=10); plt.tight_layout(); plt.show()
''')
md(nb, r'''
The forms differ in proportion: flasks have narrow necks, bowls are wide and shallow. But the classes are
**imbalanced**: 81 funnel beakers against 21 bowls and 16 flasks. **This task is the hardest.**

### 2.4 Summary of the three tasks, and a first look
''')
code(nb, r'''
rows = []
for name, (X, y, log) in tasks.items():
    vc = pd.Series(y).value_counts()
    rows.append(dict(task=name, samples=len(y), features=X.shape[1], classes=len(vc),
                     class_sizes=", ".join(f"{k} {v}" for k, v in vc.items()),
                     accuracy_of_always_guessing_largest=round(vc.iloc[0] / len(y), 2),
                     balanced_accuracy_of_guessing=round(1 / len(vc), 2)))
display(pd.DataFrame(rows))
fig, axes = plt.subplots(1, 3, figsize=(13, 3.6))
for ax, (name, (X, y, log)) in zip(axes, tasks.items()):
    Z = np.log(X + 0.5 * np.min(np.where(X > 0, X, np.inf), 0)) if log else X
    P = PCA(2).fit_transform(StandardScaler().fit_transform(Z))
    for c in np.unique(y):
        ax.scatter(P[y == c, 0], P[y == c, 1], s=14, label=c, alpha=.8)
    ax.set_title(name, fontsize=9); ax.set_xlabel("PC1"); ax.set_ylabel("PC2"); ax.legend(fontsize=7, frameon=False)
fig.suptitle("First two principal components of each dataset (after log transform for compositions)", fontsize=10)
plt.tight_layout(); plt.show()
''')
md(nb, r'''
Already in two dimensions, the pottery regions separate cleanly, the two glass sites overlap partly, and the TRB
forms overlap a lot. Any classifier, classical or quantum, has to work with this structure.
''')

# ------------------------------------------------------------- 3
md(nb, r'''
## 3 · The computational problem: classification, scored honestly

Given labelled training samples $(x_i, y_i)$, learn a rule $f(x)$ that predicts $y$ for **new** samples. Three
details decide whether a comparison is honest:

1. **Score on data the model never saw.** Use cross-validation: split the data into folds, train on some, test on
   the rest, and rotate.
2. **Use a metric that is not fooled by imbalance.** On TRB, always guessing "funnel beaker" is 69 % *accurate*
   but useless. **Balanced accuracy**, the mean of the per-class recalls, gives that rule 1/3. We report balanced
   accuracy throughout.
3. **Tune every model the same way, using training data only.** Hyperparameters (regularisation, kernel width,
   number of components) are chosen by an *inner* cross-validation inside each training set, never on the test
   fold.

Study D2 in the rapid review broke rule 2: its quantum model scored 52.1 % against a majority-class rate of about
48.9 %, which was never reported. Study D4 broke rule 3: it reported the best test-set result.
''')

# ------------------------------------------------------------- 4
md(nb, r'''
## 4 · The classical methods

| model | idea | tuned hyperparameters |
|---|---|---|
| **Majority class** | always predict the most common class (the floor) | none |
| **LDA** (linear discriminant analysis) | linear boundaries from class means and a shared covariance; the archaeometry classic | none |
| **Logistic regression** | linear boundaries from a probabilistic model | regularisation C (5 values) |
| **k-NN** | vote among the k nearest training samples | k (4 values) |
| **Random forest** | many decision trees on random subsets | tree depth (3 values) |
| **RBF-SVM** | support vector machine with a Gaussian kernel $k(x,y)=e^{-\gamma\|x-y\|^2}$ | C × γ (20 values) |

The **RBF-SVM** is the most direct rival, because the quantum model is *also* a support vector machine. Only the
kernel (the similarity measure) differs. Comparing the two isolates exactly what the quantum part contributes.

**Preprocessing** is the same for every model and is fitted on training rows only: a log transform (compositions
only), standardisation, then PCA down to **q = 4 or 8** components (q is tuned).
''')

# ------------------------------------------------------------- 5
md(nb, r'''
## 5 · The role of quantum computing

The quantum computer replaces **only the similarity calculation** inside the SVM:

```
 measurements ──► log / standardise / PCA ──► q numbers per object ──► [ SIMILARITY k(x, y) for all pairs ] ──► SVM ──► predicted group
  (classical)          (classical)              (classical)              ▲ quantum would compute this           (classical)
```

### 5.1 Step A: turn an object into a quantum state (encoding)

The q principal-component scores of an object are scaled to angles in $[0, \pi]$ and multiplied by a **bandwidth**
$s$. They drive a q-qubit circuit, the **ZZ feature map** (Havlíček et al. 2019), applied twice:

* a Hadamard gate on every qubit (creates a superposition);
* a rotation $e^{i x_j Z_j}$ on each qubit $j$ (one feature per qubit);
* an entangling rotation $e^{i(\pi-x_j)(\pi-x_k)Z_jZ_k}$ on every pair of qubits (mixes the features).

So one object becomes one state $|\psi(x)\rangle$ of $q$ qubits, a vector of $2^q$ complex amplitudes. One layer
of the circuit for q = 3:
''')
code(nb, r'''
import pennylane as qml
q_ = 3
dev = qml.device("default.qubit", wires=q_)
def feature_map(x):
    for j in range(q_): qml.Hadamard(j)
    for j in range(q_): qml.RZ(-2 * x[j], j)
    for j in range(q_):
        for k_ in range(j + 1, q_): qml.IsingZZ(-2 * (np.pi - x[j]) * (np.pi - x[k_]), wires=[j, k_])
@qml.qnode(dev)
def encode(x):
    feature_map(x); return qml.state()
print(qml.draw(encode, decimals=2)(np.array([0.3, 1.2, 2.0])))
''')
md(nb, r'''
### 5.2 Step B: the quantum kernel

The similarity between two objects is the **overlap** of their states:

$$k(x, y) = |\langle \psi(x) \mid \psi(y) \rangle|^2 \in [0, 1].$$

On a quantum chip this is measured with a "compute–uncompute" circuit: encode $x$, then *undo* the encoding of
$y$, and measure. The fraction of shots that return all zeros estimates $k(x,y)$:
''')
code(nb, r'''
@qml.qnode(qml.device("default.qubit", wires=q_, shots=1024))
def overlap(x, y):
    feature_map(x); qml.adjoint(feature_map)(y)
    return qml.probs(wires=range(q_))
x, y = np.array([0.3, 1.2, 2.0]), np.array([0.5, 1.0, 2.2])
print(qml.draw(overlap, decimals=1)(x, y))
p0 = overlap(x, y)[0]
exact = kernel(x[None], y[None], reps=1)[0, 0]
print(f"\nk(x, y) estimated from 1,024 shots = {p0:.3f};   exact value = {exact:.3f}")
''')
md(nb, r'''
For a training set of $n$ objects, the SVM needs $n(n-1)/2$ such circuits, and each new object needs $n$ more,
every one repeated about a thousand times. With 4–8 qubits, the states have only 16–256 amplitudes, so a laptop
can compute every kernel value **exactly**. That is what `qkernel.py` does, and it is checked gate by gate against
PennyLane:
''')
code(nb, r'''
for q2, r2 in ((3, 2), (4, 2), (6, 2)):
    print(f"q = {q2}, two layers: max |K_ours - K_PennyLane| = {check_against_pennylane(q2, r2):.1e}")
''')
md(nb, r'''
### 5.3 The bandwidth problem: kernel concentration

If the angles are large (large $s$) and there are many qubits, the states of *any* two different objects become
almost orthogonal. Every similarity is then close to 0, the kernel matrix looks like the identity, and the SVM
learns nothing. This is **exponential concentration** (Thanasilp et al. 2024). Telling such tiny kernel values apart
on hardware would also need a huge number of shots. Live example with the glass data, 8 qubits, samples sorted by
site:
''')
code(nb, r'''
X, y, log = tasks["glass_site"]
prep = Prep(8, log).fit(X); order = np.argsort(y, kind="stable")
fig, axes = plt.subplots(1, 4, figsize=(13, 3.2))
for ax, s in zip(axes, (0.025, 0.1, 0.25, 1.0)):
    K = kernel(prep.angles(X[order], s)); off = K[np.triu_indices(len(K), 1)]
    ax.imshow(K, vmin=0, vmax=1, cmap="viridis"); ax.set_xticks([]); ax.set_yticks([])
    ax.set_title(f"s = {s}: mean off-diagonal {off.mean():.3f}", fontsize=9)
fig.suptitle("Quantum kernel matrices (glass; Leicester samples first, then Mancetter)", fontsize=10); plt.show()
conc = pd.read_csv(os.path.join(RES, "concentration.csv"))
display(conc.pivot_table(index=["task", "q"], columns="s", values="offdiag_mean").round(3)
        .style.set_caption("Mean off-diagonal kernel value, all tasks (1 = all identical, 0 = all orthogonal)"))
''')
md(nb, r'''
The quantum kernel only carries information when $s$ is small. In that regime the circuit stays close to
"classical-looking" behaviour (section 7.3).

### 5.4 Why one might hope for an advantage, and why theory is sceptical

* **Hope:** the feature map embeds data in a $2^q$-dimensional space that may be hard to reproduce classically,
  so the kernel could capture structure other kernels miss.
* **Scepticism:**
  * For **classical** data like oxide percentages, fidelity kernels show no advantage in large numerical studies
    (Slattery et al. 2023).
  * Hard-to-simulate kernels tend to concentrate, which makes them unlearnable.
  * At 4–8 qubits, nothing is hard to simulate anyway.
''')

# ------------------------------------------------------------- 6
md(nb, r'''
## 6 · The benchmark protocol

```
 for repeat in 1..10:                                   ┐
   split data into 5 stratified folds                   │  outer loop: 50 test folds per model and task
   for each test fold:                                  │
     inner 3-fold CV on the training part only  ──► pick q, C, γ or s, ...   (same procedure for every model)
     fit preprocessing + model on the whole training part
     score balanced accuracy on the test fold           ┘
 compare models with the corrected resampled t-test (Nadeau & Bengio 2003)
```

| design choice | why |
|---|---|
| repeated nested CV (10 × 5 outer, 3 inner) | no tuning on the test data; 50 scores give a spread |
| same preprocessing and q grid {4, 8} for all | the only difference between models is the model |
| comparable tuning budgets: 32 configurations (quantum) vs 40 (RBF-SVM) | no model gets more tuning effort |
| majority-class baseline | shows what "no learning" scores |
| corrected resampled t-test | ordinary t-tests on overlapping CV folds are too optimistic |
| extra runs: 1,024 shots per kernel entry; extended bandwidth grid | realism and robustness checks |

### 6.1 A quick, *unfair* version, to show why the protocol matters

One single 5-fold split with hand-picked settings, on the glass data:
''')
code(nb, r'''
from sklearn.model_selection import StratifiedKFold
from sklearn.svm import SVC
from sklearn.metrics import balanced_accuracy_score
X, y, log = tasks["glass_site"]
res = {"RBF-SVM (C=10, gamma=0.1)": [], "Quantum kernel SVM (q=4, s=0.1, C=10)": []}
for tr, te in StratifiedKFold(5, shuffle=True, random_state=0).split(X, y):
    p8, p4 = Prep(8, log).fit(X[tr]), Prep(4, log).fit(X[tr])
    m = SVC(C=10, gamma=0.1, class_weight="balanced").fit(p8.transform(X[tr]), y[tr])
    res["RBF-SVM (C=10, gamma=0.1)"].append(balanced_accuracy_score(y[te], m.predict(p8.transform(X[te]))))
    A, B = p4.angles(X[tr], 0.1), p4.angles(X[te], 0.1)
    mq = SVC(kernel="precomputed", C=10, class_weight="balanced").fit(kernel(A), y[tr])
    res["Quantum kernel SVM (q=4, s=0.1, C=10)"].append(balanced_accuracy_score(y[te], mq.predict(kernel(B, A))))
for k_, v_ in res.items(): print(f"{k_:40s} balanced accuracy {np.mean(v_):.3f} ± {np.std(v_):.3f}")
''')
md(nb, r'''
With this one split and these hand-picked settings, the quantum kernel *looks* better. But the fold-to-fold spread
(±) is as large as the gap. A result like this, reported on its own, is what several published studies did. The
full protocol below removes the illusion.
''')

# ------------------------------------------------------------- 7
md(nb, r'''
## 7 · Results

### 7.1 Balanced accuracy, 50 test folds per model and task
''')
code(nb, r'''
summ = pd.read_csv(os.path.join(RES, "summary.csv"))
ext = pd.read_csv(os.path.join(RES, "sensitivity_bandwidth.csv"))
tab = summ.pivot_table(index="model", columns="task", values="bal_acc_mean")[["pottery_region", "glass_site", "trb_form"]]
tab.loc["Quantum kernel SVM (extended bandwidth grid)"] = ext.set_index("task").bal_acc_mean.reindex(tab.columns).values
order = ["Majority class", "LDA", "Logistic regression", "k-NN", "Random forest", "RBF-SVM",
         "Quantum kernel SVM", "Quantum kernel SVM (1024 shots)", "Quantum kernel SVM (extended bandwidth grid)"]
display(tab.loc[order].round(3).style.background_gradient(cmap="Greens", axis=0, vmin=0.3, vmax=1)
        .set_caption("Balanced accuracy, mean over 50 test folds"))
fs = pd.read_csv(os.path.join(RES, "fold_scores.csv"))
fig, axes = plt.subplots(1, 3, figsize=(14, 3.8), sharey=True)
mods = ["Majority class", "LDA", "Logistic regression", "k-NN", "Random forest", "RBF-SVM", "Quantum kernel SVM"]
for ax, t in zip(axes, ["pottery_region", "glass_site", "trb_form"]):
    data = [fs[(fs.task == t) & (fs.model == m)].bal_acc for m in mods]
    b = ax.boxplot(data, patch_artist=True, widths=.6)
    for patch, m in zip(b["boxes"], mods): patch.set_facecolor("#7b5ea7" if "Quantum" in m else "#9fd3c0")
    ax.set_xticks(range(1, len(mods) + 1)); ax.set_xticklabels([m.replace(" ", "\n") for m in mods], fontsize=7)
    ax.set_title(t, fontsize=9)
axes[0].set_ylabel("balanced accuracy per test fold"); plt.tight_layout(); plt.show()
''')
md(nb, r'''
### 7.2 Are the differences real? Corrected resampled t-tests
''')
code(nb, r'''
tests = pd.read_csv(os.path.join(RES, "tests.csv"))
t = tests[tests.comparison.isin(["QK-SVM minus RBF-SVM", "QK-SVM minus Logistic regression", "QK-SVM minus Majority class"])].copy()
t["significant (p < 0.05)"] = t.p < 0.05
display(t.assign(p=t.p.map(lambda v: f"{v:.2g}")).round(3))
e = ext[["task", "bal_acc_mean", "minus_rbf_svm", "p", "chosen_s"]].copy()
display(e.assign(p=e.p.map(lambda v: f"{v:.2g}")).round(3)
        .style.set_caption("Extended bandwidth grid (s down to 0.01): quantum kernel minus RBF-SVM"))
''')
md(nb, r'''
These are uncorrected tests. The next subsection gives the pre-specified analysis reported in the paper.

### 7.2b Confidence intervals, Holm correction and the smallest difference of interest

The analysis reported in the paper (`../../case3_qml/equivalence.py` → `results/equivalence.csv`):
* **Primary comparison, one per task:** quantum-kernel SVM minus RBF-SVM (the classical model of the same family),
  with a 95 % confidence interval from the corrected resampled t-test (Nadeau & Bengio 2003). The three primary
  p-values are **Holm-corrected**.
* **Secondary comparisons** (quantum kernel minus the best classical model of each task) and the **sensitivity**
  rows (extended bandwidth grid) are reported without correction.
* **Smallest difference of interest: 0.05 balanced accuracy** (about one find in twenty). If the upper end of the
  interval lies below +0.05, a quantum gain of that size or more is excluded.
''')
code(nb, r'''
eq = pd.read_csv(os.path.join(RES, "equivalence.csv"))
eqv = eq.assign(**{"95% CI": [f"{lo:+.3f} to {hi:+.3f}" for lo, hi in zip(eq.ci_low, eq.ci_high)],
                   "p": eq.p.map(lambda v: f"{v:.2g}"),
                   "p (Holm)": eq.p_holm.map(lambda v: "" if pd.isna(v) else f"{v:.2g}"),
                   "gain ≥ 0.05 excluded": eq.excludes_gain_ge_delta.map({True: "yes", False: "no"})})
display(eqv[["task", "role", "quantum", "classical", "mean_diff", "95% CI", "p", "p (Holm)", "gain ≥ 0.05 excluded"]]
        .round(3).style.hide(axis="index").set_caption("Quantum kernel minus classical, balanced accuracy (50 test folds)"))
prim = eq[eq.role == "primary"].set_index("task")
print("Primary comparisons significant after Holm correction:", int((prim.p_holm < 0.05).sum()), "of", len(prim))
print("Tasks on which a quantum gain >= 0.05 is excluded (primary):", list(prim.index[prim.excludes_gain_ge_delta]))
''')
md(nb, r'''
**Reading the tables.**
1. The quantum kernel is far better than guessing on every task, so it does learn.
2. **Primary comparison.** Against the RBF-SVM the quantum kernel differs by −0.014 (95 % CI −0.059 to 0.032) on
   pottery, −0.016 (−0.084 to 0.051) on glass and −0.117 (−0.232 to −0.001) on TRB form. After Holm correction none
   of the three differences is significant (p = 1.00, 1.00 and 0.14). The upper bounds **exclude a quantum gain of
   0.05 or more on pottery and TRB form**; on glass the bound reaches 0.05.
3. **Secondary.** The quantum kernel is worse than logistic regression on TRB form (−0.145, −0.252 to −0.039;
   uncorrected p = 0.008).
4. **Bandwidth.** With the pre-specified grid the quantum kernel picked the smallest bandwidth on offer in 146 of
   150 folds, on the edge of its search space. With the grid extended downwards its TRB score rises to **0.86**,
   close to the RBF-SVM (+0.016, −0.084 to 0.115), and the other tasks barely move. But the extended grid gives the
   quantum model **more tuning than any classical model received**, and with it a TRB gain of up to about 0.11 can
   no longer be excluded.
5. Realistic finite shots (1,024 per kernel entry) lower TRB further (0.72 → 0.67).

The accuracy evidence therefore shows that the quantum kernel is **not better by a margin that matters on two tasks
and is inconclusive on the third**. The verdict rests on cost and type of speed-up, not on accuracy alone.

### 7.3 Is the quantum kernel just a Gaussian kernel in disguise?

For each bandwidth, the table gives the best correlation between the quantum kernel and any Gaussian (RBF) kernel.
''')
code(nb, r'''
cl = pd.read_csv(os.path.join(RES, "classical_likeness.csv"))
display(cl.pivot_table(index=["task", "q"], columns="s", values="best_rbf_corr").round(2)
        .style.set_caption("Best correlation with any Gaussian (RBF) kernel"))
''')
md(nb, r'''
The correlation is 0.41–0.91, so the quantum kernel is a genuinely **different** similarity measure, not a copy of
the Gaussian one. It just does not separate archaeological groups any better.

### 7.4 What it would cost on a real quantum computer
''')
code(nb, r'''
cost = pd.read_csv(os.path.join(RES, "cost.csv"))
c = cost[["task", "n_train", "n_test", "kernel_circuits", "shots_per_circuit", "total_shots", "total_shots_with_tuning",
          "rbf_svm_fit_predict_s"]].copy()
for k_ in ("total_shots", "total_shots_with_tuning"): c[k_] = c[k_].map(lambda v: f"{v:.1e}")
c["rbf_svm_fit_predict_s"] = c.rbf_svm_fit_predict_s.map(lambda v: f"{v*1000:.2f} ms")
display(c.rename(columns={"rbf_svm_fit_predict_s": "RBF-SVM fit + predict (laptop)"}))
''')
md(nb, r'''
One fit of the quantum model needs **1–7 million shots**, and over **10⁸** with tuning. The classical RBF-SVM fits
and predicts in **under a millisecond**. The number of circuits grows with the **square** of the number of samples,
so larger collections make it worse.

### 7.5 What this means for the published claims

| study | claim | what our controlled benchmark shows |
|---|---|---|
| D2 (Perge pottery) | QSVC 52.1 % vs decision tree 72.6 % accuracy | a quantum kernel need not be that bad; D2's gap probably comes from its setup (no balanced metric, no tuning) |
| D3 (Andes Pb isotopes) | quantum clustering silhouette 0.49 vs 0.37 | unequal tuning; not tested here |
| D4 (museum images) | +0.7–1.0 % F1 from a hybrid quantum layer | gains of this size are well inside the fold-to-fold spread seen here (standard deviation 0.05–0.11) |

Most of the gaps reported in the literature, in either direction, are best explained by **how the studies were
evaluated**, not by the quantum part.
''')

# ------------------------------------------------------------- 8
md(nb, r'''
## 8 · Verdict against the usefulness criteria

| criterion | rating | why |
|---|---|---|
| **C1** classical difficulty | U | LDA and logistic regression reach 0.82–0.96 balanced accuracy in < 1 ms |
| **C2** type of speed-up | U | 4–8 qubits are simulable exactly; no advantage expected for fidelity kernels on classical data |
| **C3** resources | U | 1–7 million shots per fit; kernel values concentrate |
| **C4** input / output | U | circuits grow with the square of the sample count; every sample must be encoded into a circuit |
| **C5** archaeological payoff | U | never significantly better than classical (gains above 0.05 excluded on 2 of 3 tasks); same groupings |

**Conclusion.** Quantum-kernel classification of archaeological measurements is **not useful**. It is never
significantly better than the classical models (a gain of 0.05 or more is excluded on two of three tasks; the third
is inconclusive once the quantum model gets extra tuning), and it costs millions of circuit runs against
milliseconds. The verdict rests on cost and type of speed-up, not on accuracy alone.

**Limits of this case.**
* The datasets are small teaching datasets.
* One feature map and one model family were tested.
* The shot noise is idealised (no gate noise).
* The extended-grid optimum sits at the edge of the grid for two tasks.
* With three small datasets, gains of up to 0.05–0.11 balanced accuracy cannot be excluded on two of the tasks
  (glass, primary; TRB form, extended grid).

### Glossary
* **Provenance**: the source (clay, kiln, furnace) of a material.
* **Balanced accuracy**: the mean recall over classes; 1/(number of classes) for guessing.
* **Kernel**: a similarity score between two samples used by an SVM.
* **Feature map**: the circuit that turns a sample into a quantum state.
* **Bandwidth s**: the scale of the encoding angles; too large leads to concentration.
* **Shot**: one run and measurement of a quantum circuit.
* **Nested CV**: tuning inside the training folds, scoring on untouched test folds.

Full technical write-up: `../../case3_qml/README.md`.
''')
nbf.write(nb, sys.argv[1])
