import sys, os
sys.path.insert(0, os.path.dirname(__file__))
import nbformat as nbf
from d_common import new, md, code, SETUP

nb = new()
md(nb, r'''
# Case 1 in detail · Seriation: can a quantum computer put archaeological assemblages in time order?

This is the long, step-by-step version of Case 1 of the *usefulness audit*. It explains:

1. **the archaeological problem**: what seriation is and why archaeologists need it;
2. **the data**: the nine published datasets, with one (Nelson 1916) looked at closely;
3. **the computational problem**: how "put these in order" becomes a search over $n!$ orderings;
4. **the classical methods**: the baselines a quantum method has to beat;
5. **the role of quantum computing**: which step a quantum computer would take over, and how
   (QAOA today, Grover search on a future error-corrected machine);
6. **the benchmark**: what exactly is compared, and why the comparison is fair or even generous to quantum;
7. **the results** and the **usefulness verdict**.

| What you need | Where it comes from |
|---|---|
| datasets | the `qseriate` package (`../../../qseriate/data.py`), downloaded from CRAN with checked SHA-256 hashes |
| earlier QAOA experiments E1–E14 | `../../../results/` (read only) |
| fault-tolerant resource estimate | `../../case1_resource_estimate/` (code and saved results) |

Small calculations run live in this notebook; the slow ones are read from saved results.
''')
code(nb, SETUP + r'''
CASE = os.path.join(LAYTON, "case1_resource_estimate"); RES = os.path.join(CASE, "results")
OLD = os.path.join(PROJECT, "results")
sys.path.insert(0, CASE); sys.path.insert(0, PROJECT)
from qseriate.data import load_all, load
from qseriate.dissim import brainerd_robinson, default_dissimilarity
from qseriate.objectives import objective
from qseriate.classical import ca_order, spectral_order, olo_order
from qseriate.metrics import agreement
from qseriate.qubo import seriation_qubo, qubo_energy, decode
from classical_exact import held_karp, linear_dp, inertia_brute
import estimate as est
''')

# ------------------------------------------------------------------ 1
md(nb, r'''
## 1 · The archaeological problem

Before radiocarbon dating, and still today for most sites and surface collections, archaeologists date finds
**relatively**: they put them in order from older to younger without knowing calendar years. **Seriation** is the
classic way to do this (Petrie 1899; Ford 1962; O'Brien & Lyman 1999).

The idea rests on a pattern seen in almost all material culture:

> **A style or type appears, becomes popular, then fades away.**

If you count how many sherds of each pottery type sit in each assemblage (a grave, a pit, a layer, a surface
collection), and put the assemblages in the right time order, each type's share rises and falls once. Drawn as
horizontal bars, every type forms a spindle shape, the so-called **battleship curve**.

Seriation runs this in reverse. Given the counts **but not the order**, find the order in which every type
rises and falls as smoothly as possible. That order is taken as the relative chronology.

**What a better solution would change.** The order feeds into phasing a cemetery, linking sites into a regional
sequence, or choosing which contexts to radiocarbon date. That is why the audit asks two questions: can a quantum
computer find the order faster, and would a better order change the archaeology?
''')

# ------------------------------------------------------------------ 2
md(nb, r'''
## 2 · The data

### 2.1 Nine published datasets

The project uses nine real datasets from two R packages (*archdata* and *folio*). Six have a **reference
chronology**: stratigraphy, dated castle periods, house-generation phases, typological sub-periods, or mean ceramic
dates from tree-ring dated wares. That lets us check how good a seriation is. Two of these references are **not
independent of the data**: the Bornholm sub-periods are typological, and the Zuni mean ceramic dates are computed from
the same sherd counts that are seriated. The other three datasets have no reference and are used for timing and
scale.
''')
code(nb, r'''
DS = load_all()
rows = []
for k, d in DS.items():
    rows.append(dict(key=k, dataset=d.name, region=d.region, period=d.period,
                     assemblages_n=d.n, types=d.counts.shape[1], data_kind=d.kind,
                     ground_truth=d.truth, source=d.citation))
tab = pd.DataFrame(rows).sort_values("assemblages_n").reset_index(drop=True)
display(tab)
''')
md(nb, r'''
* **counts**: number of sherds (or objects) of each type in each assemblage.
* **incidence**: presence (1) or absence (0) of each type, for example in a grave (Bornholm).
* The sizes range from **n = 5** assemblages (Compiègne) to **n = 77** (Bornholm). As shown below, n is what
  decides how hard the search is.

### 2.2 A close look at Nelson (1916), Pueblo San Cristóbal

N. C. Nelson excavated a 10-foot column in a midden at Pueblo San Cristóbal, New Mexico, in 1-foot levels, and
counted the pottery types in each level. It is one of the first stratigraphic excavations in the Americas. Because
the layers are stacked, **the true order is known**: deeper means older. Nelson's table is therefore ideal for
checking a seriation method.

(As is conventional, the long-lived Corrugated ware is left out: it does not change with time, so it carries no
dating information.)
''')
code(nb, r'''
nel = DS["nelson"]
C = nel.counts
display(C.assign(total=C.sum(1)).style.background_gradient(cmap="Oranges", axis=None, subset=list(C.columns))
        .set_caption("Nelson (1916): sherd counts per 1-ft level (L1 = top = youngest, L10 = bottom = oldest)"))
''')
code(nb, r'''
def battleship(Cdf, ax, title):
    P = Cdf.div(Cdf.sum(1), axis=0).to_numpy()          # row percentages
    nrow, ncol = P.shape
    for j in range(ncol):
        ax.barh(np.arange(nrow), P[:, j] * 0.9, left=j - P[:, j] * 0.45, height=0.85, color=plt.cm.tab10(j % 10))
    ax.set_yticks(range(nrow)); ax.set_yticklabels(Cdf.index, fontsize=7); ax.invert_yaxis()
    ax.set_xticks(range(ncol)); ax.set_xticklabels(Cdf.columns, rotation=40, ha="right", fontsize=7)
    ax.set_title(title, fontsize=9)

true_order = np.argsort(-nel.true_rank)                   # youngest (top, L1) first, oldest (L10) last
rng = np.random.default_rng(3); shuffled = rng.permutation(nel.n)
fig, axes = plt.subplots(1, 2, figsize=(11, 3.8))
battleship(C.iloc[true_order], axes[0], "True (stratigraphic) order: each type rises and falls once")
battleship(C.iloc[shuffled], axes[1], "Same data, order unknown: what the seriation must solve")
plt.tight_layout(); plt.show()
''')
md(nb, r'''
On the left, Type I dominates the deep levels and fades upwards, while the Type II wares rise
and then fall. On the right the same rows are shuffled and the pattern is gone. **Seriation must recover the left
picture from the right one.**

### 2.3 From counts to a dissimilarity matrix

All the optimisation methods (classical and quantum) work on a matrix $D$ of **dissimilarities** between pairs of
assemblages. For count data we use the **Brainerd–Robinson** coefficient, a standard choice in archaeology. It
compares the percentage profiles of two assemblages $a$ and $b$ over the types $k$:

$$d_{ab} = \sum_k \left| 100\frac{c_{ak}}{\sum_l c_{al}} - 100\frac{c_{bk}}{\sum_l c_{bl}} \right| \in [0, 200].$$

Here $d_{ab} = 0$ means identical type proportions, and 200 means no type in common. For presence/absence data the
Jaccard distance is used instead.

If the data follow the battleship model, then in the true order **$D$ grows steadily away from the diagonal**
(a "Robinson" matrix). The left panel shows this; the right panel is what the analyst actually receives.
''')
code(nb, r'''
D = brainerd_robinson(C)
fig, axes = plt.subplots(1, 2, figsize=(9.5, 3.8))
for ax, o, t in ((axes[0], true_order, "D in the true order"), (axes[1], shuffled, "D in a random order")):
    im = ax.imshow(D[np.ix_(o, o)], cmap="magma_r", vmin=0, vmax=200)
    ax.set_xticks(range(nel.n)); ax.set_xticklabels(C.index[o], fontsize=7, rotation=90)
    ax.set_yticks(range(nel.n)); ax.set_yticklabels(C.index[o], fontsize=7); ax.set_title(t, fontsize=9)
fig.colorbar(im, ax=axes, shrink=.8, label="Brainerd–Robinson dissimilarity")
plt.show()
''')

# ------------------------------------------------------------------ 3
md(nb, r'''
## 3 · The computational problem

### 3.1 Seriation as optimisation

We look for the ordering (a permutation $\pi$ of the $n$ assemblages, where $p_i$ is the position of assemblage
$i$) that makes $D$ look as "Robinson" as possible. That is scored by an objective function

$$F(\pi) = \sum_{i<j} d_{ij}\; h\big(|p_i - p_j|\big),$$

which we **minimise**. Three choices of $h$ are standard:

| objective | $h(k)$ | in words | known as |
|---|---|---|---|
| **path** | 1 if $k=1$, else 0 | sum of the dissimilarities between neighbours only | shortest Hamiltonian path (a travelling-salesman variant) |
| **linear** | $-k$ | similar units close together, dissimilar units far apart | Hubert's linear criterion |
| **inertia** | $-k^2$ | the same, penalised quadratically | equivalent to 2-SUM; related to spectral seriation |

An ordering and its reverse score the same (seriation cannot tell old from young without outside information), so
there are $n!/2$ distinct candidates.

### 3.2 Why this looks like a job for a quantum computer

The number of candidate orderings explodes:
''')
code(nb, r'''
from math import factorial, log10
rows = []
for n in (5, 8, 10, 16, 20, 30, 57, 77):
    k = factorial(n) // 2
    rows.append(dict(n=n, orderings=f"{k:.3e}" if k > 1e6 else f"{k:,}", log10_orderings=round(log10(k), 1),
                     datasets=", ".join(t for t, d in DS.items() if d.n == n) or "-"))
display(pd.DataFrame(rows))
''')
md(nb, r'''
For Bornholm (n = 77) there are about $10^{113}$ orderings, far more than the ~$10^{80}$ atoms in the observable
universe. "Huge search space" is the usual argument for trying quantum optimisation. The point of this case is to
test that argument properly. A huge search space does **not** mean the problem is hard in practice: good classical
algorithms never look at most of the orderings.

### 3.3 Scoring orderings on Nelson

The cell scores the true order, the shuffled order, and the reverse of the true order with all three objectives.
Lower is better.
''')
code(nb, r'''
cands = {"true (stratigraphic) order": true_order, "reversed true order": true_order[::-1], "random order": shuffled}
display(pd.DataFrame({name: {obj: objective(o, D, obj) for obj in ("path", "linear", "inertia")} for name, o in cands.items()}).T.round(1))
''')

# ------------------------------------------------------------------ 4
md(nb, r'''
## 4 · The classical methods (what quantum has to beat)

There are two families of classical methods. A fair test needs the **best** member of each, not brute force.

**Fast approximate methods** (milliseconds, no guarantee of the optimum):
* **Correspondence analysis (CA)**, the archaeological standard: order by the first CA axis.
* **Spectral seriation**: order by the Fiedler vector of the similarity graph.
* **Optimal leaf ordering (OLO)**: a hierarchical clustering tree, flipped to make neighbours similar.
* **Multistart local search**: random starts improved by swapping pairs.

**Exact methods** (guaranteed optimum, exponential time):
* **path**: Held–Karp dynamic programming, $O(2^n n^2)$.
* **linear**: a subset dynamic program **derived in this project**. The linear objective splits into "cuts":
  $\sum_{i<j} d_{ij}|p_i-p_j| = \sum_k w(S_k)$, where $S_k$ is the set of the first $k$ units, so the optimum is
  a best path through the $2^n$ subsets, $O(2^n n)$.
* **inertia**: no comparable shortcut is known (2-SUM is NP-hard), so the exact method is enumeration of all
  $n!/2$ orderings.

### 4.1 Running all of them on Nelson

Kendall's |τ| measures agreement with the stratigraphic truth: 1 is perfect, 0 is no agreement.
''')
code(nb, r'''
import time
def run(f):
    t = time.perf_counter(); o = f(); return np.asarray(o), time.perf_counter() - t
methods = {
    "Correspondence analysis": lambda: ca_order(C),
    "Spectral": lambda: spectral_order(D),
    "Optimal leaf ordering": lambda: olo_order(D),
    "Exact path (Held–Karp)": lambda: held_karp(D)[0],
    "Exact linear (subset DP)": lambda: linear_dp(D)[0],
    "Exact inertia (enumerate 10!/2)": lambda: inertia_brute(D)[0],
}
rows = []
for name, f in methods.items():
    o, t = run(f)
    rows.append(dict(method=name, abs_kendall_tau=agreement(o, nel.true_rank)["abs_tau_b"], seconds=t,
                     **{f"{obj} score": objective(o, D, obj) for obj in ("path", "linear", "inertia")},
                     order=" ".join(C.index[o])))
res = pd.DataFrame(rows)
display(res.style.format({"abs_kendall_tau": "{:.2f}", "seconds": "{:.4f}", "path score": "{:.1f}",
                          "linear score": "{:.0f}", "inertia score": "{:.0f}"}).hide(axis="index"))
''')
md(nb, r'''
Things to notice:
* Every method recovers the chronology well (|τ| ≈ 0.73–0.91), and every one runs in **well under a second**
  (the first call of the compiled exact solvers includes a one-off compile time).
* The **exact optimum of one objective is not "the truth"**. The path optimum (|τ| = 0.91, tied with OLO) agrees
  best with the stratigraphy here; the linear and inertia optima reach 0.87 and CA 0.73. A perfect optimiser only answers the mathematical question exactly.
  It does not answer the archaeological question better. This matters for the payoff criterion C5 below.

### 4.2 How exact classical cost grows with n

These run times were measured on one CPU core by `estimate.py` and fitted as *constant × work*, then
extrapolated.
''')
code(nb, r'''
tim = pd.read_csv(os.path.join(RES, "classical_timings.csv")); k = est.fit_constants(tim)
fig, ax = plt.subplots(figsize=(6.5, 3.6))
for obj, g in tim.groupby("objective"):
    ax.semilogy(g.n, g.seconds, "o", label=f"{obj} (measured)")
    nn = np.arange(4, 31)
    ax.semilogy(nn, [est.classical_seconds(obj, int(x), k) for x in nn], "-", alpha=.5)
ax.axhline(3600, color="0.6", ls=":"); ax.text(4.2, 5000, "1 hour", fontsize=7)
ax.axhline(3.156e7, color="0.6", ls=":"); ax.text(4.2, 5e7, "1 year", fontsize=7)
ax.set_xlabel("assemblages n"); ax.set_ylabel("seconds to the exact optimum"); ax.legend(frameon=False, fontsize=8)
plt.show()
''')
md(nb, r'''
* **Path and linear** stay exact up to roughly n ≈ 25–30 within hours.
* **Inertia** by enumeration becomes infeasible beyond n ≈ 17.
* The fast heuristics reach the best-known value on **every** dataset in **under a second** (section 7). That is
  the real bar any quantum method faces.
''')

# ------------------------------------------------------------------ 5
md(nb, r'''
## 5 · The role of quantum computing

A quantum computer would take over exactly **one step** of the workflow:

```
 sherd counts ──► dissimilarity D ──► [ SEARCH for the best ordering ] ──► ordering ──► archaeological reading
  (classical)        (classical)        ▲ quantum would replace this       (classical)      (archaeologist)
```

The data handling and the interpretation stay classical. The quantum part receives $D$ (n(n−1)/2 numbers) and
must return one ordering. Two quantum strategies exist, for two hardware generations.

### 5.1 Near-term: QAOA on a QUBO (experiments E1–E14)

**Encoding.** Use $n^2$ qubits $x_{i,t}$, where $x_{i,t} = 1$ means "assemblage $i$ is at position $t$". A valid
ordering has exactly one 1 in every row and every column of this $n \times n$ grid (a permutation matrix). The
objective plus a **penalty** for invalid grids becomes a quadratic function of the bits, a **QUBO**:

$$H(x) = \underbrace{\sum_{t}\sum_{i\neq j} d_{ij}\,x_{i,t}\,x_{j,t+1}}_{\text{path objective}}
       + A\sum_i\Big(1-\sum_t x_{i,t}\Big)^2 + A\sum_t\Big(1-\sum_i x_{i,t}\Big)^2 .$$

**QAOA** (the Quantum Approximate Optimisation Algorithm) prepares a quantum state by alternating "cost" and
"mixer" layers, then measures it. Bitstrings with low $H$ should come out more often. It is a **heuristic**:
nothing guarantees it finds the optimum or beats classical methods.

The cell below builds the QUBO for the first 4 Nelson levels and checks every one of the $2^{16}$ bitstrings.
That shows how sparse the valid answers are.
''')
code(nb, r'''
sub = [0, 3, 6, 9]                                     # four Nelson levels: L1, L4, L7, L10
D4 = D[np.ix_(sub, sub)]; n4 = 4
U, const, A = seriation_qubo(D4, objective="path")
X = ((np.arange(2 ** (n4 * n4))[:, None] >> np.arange(n4 * n4)[::-1]) & 1)   # all 65,536 bitstrings
E = qubo_energy(X, U, const)
valid = np.array([decode(x, n4)[1] for x in X])
best = X[np.argmin(E)]; order_best, _ = decode(best, n4)
print(f"qubits = n^2 = {n4*n4};  bitstrings = 2^16 = {len(X):,};  valid orderings = {valid.sum()} (= 4!)")
print(f"fraction of bitstrings that are valid orderings: {valid.mean():.5f}")
print(f"lowest QUBO energy {E.min():.1f} -> ordering {[C.index[sub][i] for i in order_best]}")
print(f"exact path optimum on these 4 levels: {[C.index[sub][i] for i in held_karp(D4)[0]]}, value {held_karp(D4)[1]:.1f}")
print("penalty A =", round(A, 1))
''')
md(nb, r'''
Only 24 of the 65,536 bitstrings (0.04 %) are valid orderings. For n = 10, 100 qubits would hold $2^{100}$
bitstrings, of which $10!$ are valid. The quantum state must put its probability on that tiny valid subset
**and** on the best ordering inside it. On real noisy hardware this fails early:
''')
code(nb, r'''
hw = pd.read_csv(os.path.join(OLD, "e9_hardware.csv"))
display(hw[["backend", "dataset", "n", "qubits", "p", "two_qubit_gates", "ideal_P_optimal", "device_P_valid",
            "device_P_optimal", "random_valid_P_optimal"]].round(3)
        .rename(columns={"p": "QAOA layers", "ideal_P_optimal": "P(optimal), noiseless",
                         "device_P_valid": "P(valid), noisy device model", "device_P_optimal": "P(optimal), noisy",
                         "random_valid_P_optimal": "P(optimal), random guess"}))
''')
md(nb, r'''
On the IBM *Fez* noise model, even **n = 3–4 assemblages** give hundreds to thousands of two-qubit gates. The
probability of getting a valid ordering at all drops from about 0.2 (n = 3) to **0** (n = 4), and the chance of
the optimum falls below random guessing. Earlier experiments
also tried better encodings: XY mixers that never leave the valid subspace (E3), and quantum large-neighbourhood
search that optimises small windows (E5–E6). These run in *noiseless simulation* and reach the best-known values,
but they are slower than classical local search and add nothing it does not already find.

### 5.2 Fault-tolerant: Grover search

On a future **error-corrected** machine, the strongest general tool is **Grover search**, which finds a marked item
among $N$ in about $\frac{\pi}{4}\sqrt{N}$ steps instead of $N$. For seriation:

1. **Prepare** an equal superposition of all $N = n!/2$ orderings (positions in $\lceil \log_2 n \rceil$-qubit
   registers).
2. **Oracle**: compute $F(\pi)$ *inside the quantum computer* with reversible arithmetic, and flip the sign of the
   orderings with $F \le$ threshold.
3. **Diffuse**: reflect about the starting state. Repeat steps 2–3 about $\frac{\pi}{4}\sqrt{N}$ times, then
   measure.

The toy below simulates the *idea* exactly on $N = 4!/2 = 12$ candidate orderings of the four Nelson levels,
marking the inertia optimum. One measurement after the right number of iterations returns the optimum with high
probability.
''')
code(nb, r'''
import itertools
perms = [p for p in itertools.permutations(range(4)) if p[0] < p[-1]]          # one of each reversed pair
F = np.array([objective(p, D4, "inertia") for p in perms]); N = len(perms)
marked = F <= F.min() + 1e-9
amp = np.ones(N) / np.sqrt(N); probs = []
for it in range(6):
    probs.append((amp[marked] ** 2).sum())
    amp[marked] *= -1                         # oracle: flip the sign of the best ordering(s)
    amp = 2 * amp.mean() - amp                # diffusion: reflect about the mean
k_opt = int(np.floor(np.pi / 4 * np.sqrt(N / marked.sum())))
fig, ax = plt.subplots(figsize=(5.5, 3))
ax.bar(range(6), probs, color=["#7b5ea7" if i == k_opt else "#bbb" for i in range(6)])
ax.set_xlabel("Grover iterations"); ax.set_ylabel("P(measure the optimum)")
ax.set_title(f"N = {N} orderings, 1 marked: best after {k_opt} iterations (classical guessing needs ~N/2 = {N//2})", fontsize=9)
plt.show()
''')
md(nb, r'''
For 12 items the gain is trivial. For $n!/2$ items the gain is a **square root**: $\sqrt{n!/2}$ instead of
$n!/2$. Three facts decide whether that helps:

* **Against exact enumeration (inertia)** the gain is real: $\sqrt{n!}$ versus $n!$.
* **Against dynamic programming (path, linear)** there is no gain: $\sqrt{n!}$ grows *faster* than $2^n$ from
  n = 9 onwards.
* **Every quantum step is slow.** One Grover iteration needs thousands to millions of fault-tolerant Toffoli
  gates, each taking about 1–100 µs once error correction is included. A CPU does about $10^9$ simple operations
  per second.
''')
code(nb, r'''
nn = np.arange(4, 25)
fig, ax = plt.subplots(figsize=(6.3, 3.4))
ax.semilogy(nn, [np.sqrt(factorial(int(x)) / 2) for x in nn], label=r"Grover iterations  $\sqrt{n!/2}$", color="#7b5ea7")
ax.semilogy(nn, 2.0 ** nn, label=r"dynamic programming  $2^n$", color="#2a7f62")
ax.semilogy(nn, [factorial(int(x)) / 2 for x in nn], label=r"enumeration  $n!/2$", color="#c0392b")
ax.axvline(9, color="0.6", ls=":"); ax.text(9.3, 1e3, r"$\sqrt{n!}>2^n$ from n = 9", fontsize=8)
ax.set_xlabel("assemblages n"); ax.set_ylabel("number of steps"); ax.legend(frameon=False, fontsize=8); plt.show()
''')
md(nb, r'''
### 5.3 What one Grover iteration costs (hand-counted)

`estimate.py` counts the Toffoli gates (the expensive gate in error-corrected machines) of a full iteration:
prepare the positions, compute $F$ with $w = 16$-bit reversible adders (Gidney 2018: $m$ Toffolis per $m$-bit
addition), compare with the threshold, uncompute, and reflect. It then turns logical qubits and gates into
physical qubits with the surface-code model:

| assumption | value |
|---|---|
| physical error rate | $p = 10^{-3}$ (threshold $10^{-2}$) |
| logical error per qubit per round | $0.1\,(p/p_{th})^{(d+1)/2}$ |
| total failure budget | 1 % |
| physical qubits per logical qubit | $2d^2$ (magic-state factories **not** counted, which favours quantum) |
| time per Toffoli | 1 µs (optimistic), 10 µs (central), 100 µs (conservative) |
| Grover iterations | $(\pi/4)\sqrt{n!/2}$, assuming the **optimal threshold is known** (favours quantum) |
''')
code(nb, r'''
rows = []
for n in (5, 10, 16, 20):
    for obj in ("path", "linear", "inertia"):
        tof, q = est.qcost(n, obj); it = est.grover_iterations(n)
        rows.append(dict(n=n, objective=obj, logical_qubits=q, toffoli_per_iteration=f"{tof:,.0f}",
                         grover_iterations=f"{it:.2e}", total_toffoli=f"{tof * it:.2e}",
                         quantum_time_10us=est.fmt_time(tof * it * 1e-5),
                         classical_exact_1core=est.fmt_time(est.classical_seconds(obj, n, k))))
display(pd.DataFrame(rows))
''')

# ------------------------------------------------------------------ 6
md(nb, r'''
## 6 · The benchmark design

**Question:** is there any number of assemblages $n$ at which an ideal fault-tolerant Grover search reaches the
**exact** optimum faster than the best **exact** classical algorithm?

| choice | what we did | which side it favours |
|---|---|---|
| classical baseline | best exact algorithm per objective (DP, or enumeration), on **one** CPU core | quantum |
| quantum algorithm | Grover with a known threshold (no search over thresholds) | quantum |
| error correction | surface code, factories not counted | quantum |
| gate speed | swept over 1–100 µs per Toffoli | neutral (shown as a band) |
| range | every n from 4 to 80 | neutral |
| extra check | classical side on 1,000 and 10⁶ cores | classical |

If quantum loses under these generous assumptions, it loses in practice too.
''')

# ------------------------------------------------------------------ 7
md(nb, r'''
## 7 · Results

### 7.1 Head to head for n = 4 … 80
''')
code(nb, r'''
display(Image(os.path.join(RES, "fig_case1_runtime.png"), width=950))
cx = pd.read_csv(os.path.join(RES, "crossover.csv"))
cx["quantum_time"] = cx.quantum_s_at_crossover.map(lambda s: est.fmt_time(s) if s == s else "never faster")
cx["classical_time"] = cx.classical_s_at_crossover.map(lambda s: est.fmt_time(s) if s == s else "-")
cx["toffoli_time"] = (cx.toffoli_time_s * 1e6).round().astype(int).astype(str) + " µs"
display(cx[["objective", "toffoli_time", "crossover_n", "quantum_time", "classical_time", "logical_qubits"]])
''')
md(nb, r'''
* **Path and linear:** the quantum computer is **never** faster, at any n or any gate speed (it is at least about
  3,600× slower).
* **Inertia:** quantum overtakes enumeration from **n = 16 / 18 / 19** (at 1 / 10 / 100 µs per Toffoli). But at
  that point *both* sides need **2 days to 80 years** per instance.

### 7.2 Giving the classical side more than one core

Grover search parallelises badly (K machines gain only $\sqrt K$), while enumeration splits perfectly over cores.
''')
code(nb, r'''
sw = pd.read_csv(os.path.join(RES, "resource_sweep.csv")); s = sw[sw.objective == "inertia"]
out = []
for cores in (1, 1_000, 1_000_000):
    for col, tau in (("quantum_s_1us", "1 µs"), ("quantum_s_10us", "10 µs"), ("quantum_s_100us", "100 µs")):
        w = s[s[col] < s.classical_exact_s / cores]; n_star = int(w.n.min()); r = s[s.n == n_star].iloc[0]
        out.append(dict(classical_cores=f"{cores:,}", toffoli_time=tau, crossover_n=n_star,
                        quantum_time=est.fmt_time(r[col]), classical_time=est.fmt_time(r.classical_exact_s / cores)))
display(pd.DataFrame(out))
''')
md(nb, r'''
### 7.3 The nine real datasets

The last column is the practical classical answer: a multistart local search that reached the best-known
inertia value in experiment E1.
''')
code(nb, r'''
dt = pd.read_csv(os.path.join(RES, "dataset_table.csv")); d = dt[dt.objective == "inertia"].copy()
for c in ("classical_exact_s", "quantum_s_1us", "quantum_s_10us", "heuristic_best_known_s"):
    d[c] = d[c].map(est.fmt_time)
display(d[["dataset", "n", "classical_exact_s", "quantum_s_1us", "quantum_s_10us", "logical_qubits", "heuristic_best_known_s"]]
        .rename(columns={"classical_exact_s": "exact enumeration (1 core)", "quantum_s_1us": "Grover @1µs",
                         "quantum_s_10us": "Grover @10µs", "heuristic_best_known_s": "classical heuristic"}))
''')
md(nb, r'''
For the large datasets (Zuni, Münsingen, Bornholm) neither exact method will ever finish: Grover needs about
$10^{38}$–$10^{57}$ seconds, against a universe age of $4\times10^{17}$ s. Meanwhile the classical heuristic
finishes in **under a second**.

### 7.4 Would a better optimum change the archaeology?

**Accuracy on the six datasets with a reference order (experiment E1).** Six of the nine datasets have a
chronology to compare with: stratified levels (Nelson's Pueblo San Cristóbal, Compiègne), dated castle periods
(Boves), house-generation phases (Merzbach), typological sub-periods (Bornholm) and mean ceramic dates from
tree-ring-dated wares (Zuni). Accuracy is $|\tau_b|$, the absolute Kendall rank correlation between the recovered
order and the reference.

**Caution.** The datasets marked * have references that are **not independent of the data**: the Bornholm
sub-periods are typological, and the Zuni mean ceramic dates are computed from the same sherd counts that are
seriated, which favours frequency-based orderings such as CA. For n > 23 the three "optima" are best-known values
from large-neighbourhood search. Q-LNS is the hybrid search in which XY-QAOA re-optimises windows of 6 units; "–"
means not run, because the dataset is small enough to solve directly.
''')
code(nb, r'''
e1 = pd.read_csv(os.path.join(OLD, "e1_benchmarks.csv"))
REF = {"compiegne": ("Compiègne", "strata"), "merzbach": ("Merzbach", "phases"), "boves": ("Boves", "dated periods"),
       "nelson": ("Nelson", "strata"), "bornholm": ("Bornholm*", "typology"), "zuni": ("Zuni*", "ceramic dates")}
METHODS = {"CA": "CA", "Spectral": "Spectral", "OLO": "OLO", "Path optimum": "Path", "Linear optimum": "Linear",
           "Inertia optimum": "Inertia", "Q-LNS (XY-QAOA, inertia)": "Q-LNS"}
sub = e1[e1.dataset.isin(list(REF)) & e1.method.isin(list(METHODS))]
acc = sub.pivot_table(index="dataset", columns="method", values="abs_tau_b").rename(columns=METHODS)
acc = acc.reindex(index=list(REF), columns=list(METHODS.values()))
acc.insert(0, "n", e1.groupby("dataset").n.first().reindex(acc.index))
acc.insert(1, "reference", [REF[d][1] for d in acc.index])
acc.index = [REF[d][0] for d in acc.index]; acc.index.name = "dataset"
display(acc.style.format({c: "{:.2f}" for c in METHODS.values()}, na_rep="–")
        .set_caption("Seriation accuracy |τ_b| against the reference order (* = reference not independent of the data)"))
''')
md(nb, r'''
* On the three smallest datasets (Compiègne, Merzbach, Boves) every method recovers the same order.
* On Nelson's stratified levels the exact optima (0.87–0.91) do better than CA (0.73).
* On Bornholm most methods score about 0.80. On Zuni CA (0.95) beats the inertia and linear optima (0.85, 0.84) and
  the path optimum (0.22). Both references favour CA-like orderings, so these two rows must be read with care.
* The hybrid quantum search (Q-LNS) reaches the same accuracy as the exact optimum wherever both were run.
* **No objective is best everywhere**: the choice of objective and of reference matters more than the quality of
  the solver.

**Zuni subsets (experiment E2).** E2 drew 50 random subsets of the Zuni data at each of n = 8, 12, 16 and 20 and
asked whether each method agrees with the Zuni reference better than correspondence analysis (CA). The same caution
applies: the reference is computed from the same counts and favours CA. `median_diff` is the median difference in |τ| against CA (positive means better than CA); `wins`,
`ties` and `losses` count subsets; `p_holm` is a Holm-corrected Wilcoxon test.
''')
code(nb, r'''
e2 = pd.read_csv(os.path.join(OLD, "e2_significance_vs_CA.csv"))
display(e2[["n", "method", "median_diff", "wins", "ties", "losses", "p_holm"]].round(3))
''')
md(nb, r'''
No method beats plain correspondence analysis on the Zuni subsets. At n = 8 the exact inertia and linear optima tie
with it (Holm-corrected p = 0.22); at n = 12, 16 and 20 every exact optimum is **significantly worse** than CA
(p < 10⁻⁴). Together with the six-dataset table: a better optimum does not consistently give a better chronology,
so even a perfect, instant quantum optimiser would **not** reliably improve the archaeology. The choice of objective and dissimilarity matters more than
solving the optimisation exactly.
''')

# ------------------------------------------------------------------ 8
md(nb, r'''
## 8 · Verdict against the usefulness criteria

| criterion | rating | why |
|---|---|---|
| **C1** classical difficulty | U (path, linear) / N (inertia) | exact DP to n ≈ 25; heuristics reach the best-known value in < 1 s at every size |
| **C2** type of speed-up | U / N | QAOA is heuristic; Grover is at best quadratic over enumeration and none over DP |
| **C3** resources | U | QAOA fails at n = 3–4 on a noise model; Grover wins only at n ≈ 16–19 after days to decades, with 185–254 logical qubits |
| **C4** input / output | F (Grover) / N (QAOA) | small classical input (the matrix D); one ordering out |
| **C5** archaeological payoff | U | a better optimum does not consistently give a better chronology (six referenced datasets, E1; Zuni subsets, E2) |

**Conclusion.** For seriation a quantum computer offers **no practical advantage at any size**, now or with fault
tolerance. The search space is huge, but the problem is not hard in the way that would matter.

**Caveats.**
* The Toffoli counts are hand-counted. An error of 2–10× moves the crossover by only 1–2 assemblages.
* Classical timings come from one laptop.
* The Zuni and Bornholm reference orders are not independent of the data (mean ceramic dates computed from the same
  counts; typological sub-periods).
* Better quantum algorithms (for example quantum dynamic programming) could narrow the gap, but at best by a
  polynomial factor.

### Glossary
* **Assemblage**: a group of finds from one context (grave, pit, layer).
* **Seriation**: relative dating by ordering assemblages so that types rise and fall smoothly.
* **QUBO**: quadratic unconstrained binary optimisation; minimise $x^\top U x$ over bits $x$.
* **QAOA**: a near-term quantum heuristic for QUBOs.
* **Grover search**: a fault-tolerant algorithm giving a quadratic speed-up for unstructured search.
* **Toffoli gate**: a three-qubit gate; the costly operation in error-corrected machines.
* **Logical / physical qubit**: an error-corrected qubit, built from many ($2d^2$) physical qubits.

Full technical write-up: `../../case1_resource_estimate/README.md`.
''')
nbf.write(nb, sys.argv[1])
