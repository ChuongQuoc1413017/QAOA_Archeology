"""Case 3: quantum-kernel classification of archaeological finds vs classical classifiers, under a fair protocol.

Tasks (archdata 1.2-1; Carlson 2017):
  * pottery_region : RBPottery, 48 Romano-British sherds, 9 oxides -> Region (3 classes)       (Tubb et al. 1980)
  * glass_site     : RBGlass1, 105 waste-glass fragments, 11 elements -> furnace Site (2)      (Jackson 1992)
  * trb_form       : TRBPottery, 118 Neolithic vessels, 16 profile landmarks -> Form (3)       (Madsen 1988)

Protocol (identical for every model):
  * outer: stratified 5-fold CV repeated 10 times (50 test folds), seed 2026
  * inner: stratified 3-fold CV on the outer training part, picks hyperparameters by balanced accuracy
  * preprocessing fitted on training data only: log(x + c) for compositions (c = half the smallest positive value of
    each column), standardise, PCA to q components with q in {4, 8} chosen in the inner loop for ALL models
  * comparable search budgets: QK-SVM 2x16 configurations, RBF-SVM 2x20
  * metrics: balanced accuracy (primary), macro-F1, accuracy; a majority-class baseline is always reported
  * statistics: corrected resampled t-test (Nadeau & Bengio 2003) on the 50 paired fold scores

Outputs in ./results:  fold_scores.csv, summary.csv, tests.csv, shots.csv, concentration.csv, cost.csv, fig_case3.{png,pdf}
Run: python benchmark.py   (about 5-15 min)
"""
import itertools
import os
import sys
import time

import numpy as np
import pandas as pd
from scipy import stats
from sklearn.decomposition import PCA
from sklearn.discriminant_analysis import LinearDiscriminantAnalysis
from sklearn.dummy import DummyClassifier
from sklearn.ensemble import RandomForestClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, balanced_accuracy_score, f1_score
from sklearn.model_selection import RepeatedStratifiedKFold, StratifiedKFold
from sklearn.neighbors import KNeighborsClassifier
from sklearn.preprocessing import StandardScaler
from sklearn.svm import SVC

from qkernel import kernel, psd_project

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "results")
os.makedirs(OUT, exist_ok=True)
sys.path.insert(0, os.path.abspath(os.path.join(HERE, "..", "..")))
from qseriate.data import read_rda  # noqa: E402  (read-only reuse of the Case 1 data loader)

SEED = 2026
Q_GRID = (4, 8)
SHOTS = 1024


# ------------------------------------------------------------------ data
def load_tasks():
    p = read_rda("archdata", "RBPottery")
    g = read_rda("archdata", "RBGlass1")
    t = read_rda("archdata", "TRBPottery")
    oxides = ["Al2O3", "Fe2O3", "MgO", "CaO", "Na2O", "K2O", "TiO2", "MnO", "BaO"]
    elems = ["Al", "Fe", "Mg", "Ca", "Na", "K", "Ti", "P", "Mn", "Sb", "Pb"]
    land = [c for c in t.columns if c != "Form" and t[c].std() > 0]          # drop constant landmark coordinates
    return {
        "pottery_region": (p[oxides].to_numpy(float), p["Region"].astype(str).to_numpy(), True),
        "glass_site": (g[elems].to_numpy(float), g["Site"].astype(str).to_numpy(), True),
        "trb_form": (t[land].to_numpy(float), t["Form"].astype(str).to_numpy(), False),
    }


class Prep:
    """log-transform (compositions), standardise, PCA(q); fitted on training rows only."""

    def __init__(self, q, log):
        self.q, self.log = q, log

    def fit(self, X):
        if self.log:
            pos = np.where(X > 0, X, np.inf)
            self.c = 0.5 * np.min(pos, axis=0)
            self.c[~np.isfinite(self.c)] = 1e-3
            X = np.log(X + self.c)
        self.sc = StandardScaler().fit(X)
        self.pca = PCA(n_components=min(self.q, X.shape[1]), random_state=SEED).fit(self.sc.transform(X))
        Z = self.pca.transform(self.sc.transform(X))
        self.lo, self.hi = Z.min(0), Z.max(0)
        return self

    def transform(self, X):
        if self.log:
            X = np.log(np.clip(X, 0, None) + self.c)
        return self.pca.transform(self.sc.transform(X))

    def angles(self, X, s):
        """map to [0, pi] using the training range, then multiply by the bandwidth s"""
        Z = (self.transform(X) - self.lo) / np.where(self.hi > self.lo, self.hi - self.lo, 1.0)
        return s * np.pi * Z


# ------------------------------------------------------------------ models: (name, list of configs, fit_predict)
def fp_sklearn(make):
    def f(cfg, prep, Xtr, ytr, Xte):
        m = make(cfg).fit(prep.transform(Xtr), ytr)
        return m.predict(prep.transform(Xte))
    return f


def fp_qk(shots=0):
    def f(cfg, prep, Xtr, ytr, Xte, rng=None):
        A, B = prep.angles(Xtr, cfg["s"]), prep.angles(Xte, cfg["s"])
        Ktr = kernel(A, reps=2, shots=shots, rng=rng)
        if shots:
            Ktr = psd_project(Ktr)
        Kte = kernel(B, A, reps=2, shots=shots, rng=rng)
        m = SVC(kernel="precomputed", C=cfg["C"], class_weight="balanced").fit(Ktr, ytr)
        return m.predict(Kte)
    return f


def grid(**kw):
    keys = list(kw)
    return [dict(zip(keys, v)) for v in itertools.product(*kw.values())]


MODELS = {
    "Majority class": (grid(_=[0]), fp_sklearn(lambda c: DummyClassifier(strategy="most_frequent"))),
    "LDA": (grid(_=[0]), fp_sklearn(lambda c: LinearDiscriminantAnalysis())),
    "Logistic regression": (grid(C=[0.01, 0.1, 1, 10, 100]),
                            fp_sklearn(lambda c: LogisticRegression(C=c["C"], class_weight="balanced", max_iter=5000))),
    "k-NN": (grid(k=[1, 3, 5, 9]), fp_sklearn(lambda c: KNeighborsClassifier(n_neighbors=c["k"]))),
    "Random forest": (grid(depth=[None, 3, 6]),
                      fp_sklearn(lambda c: RandomForestClassifier(n_estimators=200, max_depth=c["depth"],
                                                                  class_weight="balanced", random_state=SEED, n_jobs=-1))),
    "RBF-SVM": (grid(C=[0.1, 1, 10, 100], g=[0.1, 0.3, 1, 3, 10]),
                fp_sklearn(lambda c: SVC(C=c["C"], gamma=c["g"] / 8, class_weight="balanced"))),
    "Quantum kernel SVM": (grid(C=[0.1, 1, 10, 100], s=[0.1, 0.25, 0.5, 1.0]), fp_qk(0)),
}


def scores(y, p):
    return dict(bal_acc=balanced_accuracy_score(y, p), macro_f1=f1_score(y, p, average="macro"),
                acc=accuracy_score(y, p))


def nested_cv(X, y, log, name, configs, fp):
    outer = RepeatedStratifiedKFold(n_splits=5, n_repeats=10, random_state=SEED)
    rows = []
    for fold, (tr, te) in enumerate(outer.split(X, y)):
        inner = StratifiedKFold(n_splits=3, shuffle=True, random_state=SEED + fold)
        best, best_sc = None, -1
        for q in Q_GRID:
            for cfg in configs:
                sc = []
                for itr, ite in inner.split(X[tr], y[tr]):
                    prep = Prep(q, log).fit(X[tr][itr])
                    p = fp(cfg, prep, X[tr][itr], y[tr][itr], X[tr][ite])
                    sc.append(balanced_accuracy_score(y[tr][ite], p))
                if np.mean(sc) > best_sc + 1e-12:
                    best_sc, best = np.mean(sc), (q, cfg)
        q, cfg = best
        prep = Prep(q, log).fit(X[tr])
        t0 = time.perf_counter()
        p = fp(cfg, prep, X[tr], y[tr], X[te])
        rows.append(dict(model=name, fold=fold, q=q, cfg=str(cfg), fit_predict_s=time.perf_counter() - t0,
                         n_train=len(tr), n_test=len(te), **scores(y[te], p)))
    return rows


def corrected_ttest(a, b, n_train, n_test):
    """Nadeau & Bengio (2003) corrected resampled t-test for J paired CV scores."""
    d = np.asarray(a) - np.asarray(b)
    J = len(d)
    var = d.var(ddof=1) * (1 / J + n_test / n_train)
    t = d.mean() / np.sqrt(var) if var > 0 else np.inf * np.sign(d.mean())
    return d.mean(), t, 2 * stats.t.sf(abs(t), J - 1)


def main():
    tasks = load_tasks()
    all_rows = []
    for task, (X, y, log) in tasks.items():
        print(f"\n== {task}: n={len(y)}, features={X.shape[1]}, classes={dict(pd.Series(y).value_counts())}")
        for name, (configs, fp) in MODELS.items():
            t0 = time.perf_counter()
            rows = nested_cv(X, y, log, name, configs, fp)
            for r in rows:
                r["task"] = task
            all_rows += rows
            ba = np.mean([r["bal_acc"] for r in rows])
            print(f"  {name:22s} balanced acc {ba:.3f}   ({time.perf_counter() - t0:.0f} s)")
    df = pd.DataFrame(all_rows)

    # shot noise: re-score the quantum kernel with the configuration chosen in each fold, kernel from 1024 shots
    shot_rows = []
    outer = RepeatedStratifiedKFold(n_splits=5, n_repeats=10, random_state=SEED)
    for task, (X, y, log) in tasks.items():
        chosen = df[(df.task == task) & (df.model == "Quantum kernel SVM")].set_index("fold")
        for fold, (tr, te) in enumerate(outer.split(X, y)):
            q = int(chosen.loc[fold, "q"]); cfg = eval(chosen.loc[fold, "cfg"])
            prep = Prep(q, log).fit(X[tr])
            p = fp_qk(SHOTS)(cfg, prep, X[tr], y[tr], X[te], rng=np.random.default_rng(SEED + fold))
            shot_rows.append(dict(task=task, model=f"Quantum kernel SVM ({SHOTS} shots)", fold=fold, q=q,
                                  cfg=str(cfg), n_train=len(tr), n_test=len(te), **scores(y[te], p)))
    df = pd.concat([df, pd.DataFrame(shot_rows)], ignore_index=True)
    df.to_csv(os.path.join(OUT, "fold_scores.csv"), index=False)

    summ = (df.groupby(["task", "model"])[["bal_acc", "macro_f1", "acc"]]
            .agg(["mean", "std"]).round(3))
    summ.columns = [f"{a}_{b}" for a, b in summ.columns]
    summ = summ.reset_index()
    summ.to_csv(os.path.join(OUT, "summary.csv"), index=False)

    tests = []
    for task in tasks:
        g = df[df.task == task]
        ntr, nte = g.n_train.iloc[0], g.n_test.iloc[0]
        qk = g[g.model == "Quantum kernel SVM"].sort_values("fold").bal_acc.to_numpy()
        for other in ["Majority class", "RBF-SVM", "LDA", "Logistic regression", "Random forest", "k-NN",
                      f"Quantum kernel SVM ({SHOTS} shots)"]:
            ob = g[g.model == other].sort_values("fold").bal_acc.to_numpy()
            diff, t, p = corrected_ttest(qk, ob, ntr, nte)
            tests.append(dict(task=task, comparison=f"QK-SVM minus {other}", mean_diff_bal_acc=round(diff, 4),
                              t=round(t, 2), p=p))
    tests = pd.DataFrame(tests)
    tests.to_csv(os.path.join(OUT, "tests.csv"), index=False)

    # kernel concentration: off-diagonal mean/std of the exact kernel on the full (preprocessed) data
    conc = []
    for task, (X, y, log) in tasks.items():
        for q in Q_GRID:
            prep = Prep(q, log).fit(X)
            for s in (0.1, 0.25, 0.5, 1.0):
                K = kernel(prep.angles(X, s), reps=2)
                off = K[np.triu_indices(len(K), 1)]
                conc.append(dict(task=task, q=q, s=s, offdiag_mean=off.mean(), offdiag_std=off.std(),
                                 shots_for_1sd=float(np.ceil(np.mean(off * (1 - off)) / max(off.std(), 1e-12) ** 2))))
    pd.DataFrame(conc).to_csv(os.path.join(OUT, "concentration.csv"), index=False)

    # cost: circuit executions for one final fit + prediction, vs classical wall-clock
    cost = []
    for task, (X, y, log) in tasks.items():
        n = len(y); ntr = int(round(0.8 * n)); nte = n - ntr
        circuits = ntr * (ntr - 1) // 2 + nte * ntr
        g = df[(df.task == task)]
        cost.append(dict(task=task, n_train=ntr, n_test=nte, kernel_circuits=circuits, shots_per_circuit=SHOTS,
                         total_shots=circuits * SHOTS,
                         total_shots_with_tuning=circuits * SHOTS * 2 * 4 * 3,   # q x bandwidth grid x inner folds
                         rbf_svm_fit_predict_s=g[g.model == "RBF-SVM"].fit_predict_s.median(),
                         lda_fit_predict_s=g[g.model == "LDA"].fit_predict_s.median()))
    pd.DataFrame(cost).to_csv(os.path.join(OUT, "cost.csv"), index=False)

    figure(df, tasks)
    print("\n", summ[["task", "model", "bal_acc_mean", "bal_acc_std", "macro_f1_mean"]].to_string(index=False))
    print("\n", tests.to_string(index=False))


def figure(df, tasks):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    order = ["Majority class", "LDA", "Logistic regression", "k-NN", "Random forest", "RBF-SVM",
             "Quantum kernel SVM", f"Quantum kernel SVM ({SHOTS} shots)"]
    colors = ["0.7"] * 6 + ["#7b5ea7", "#b9a3d6"]
    titles = {"pottery_region": "Romano-British pottery → region (n=48)",
              "glass_site": "Romano-British glass → furnace site (n=105)",
              "trb_form": "TRB vessels → form (n=118)"}
    fig, axes = plt.subplots(1, 3, figsize=(13, 4), sharex=True)
    for ax, task in zip(axes, tasks):
        g = df[df.task == task]
        data = [g[g.model == m].bal_acc.to_numpy() for m in order]
        means = [d.mean() for d in data]
        ax.barh(range(len(order)), means, color=colors)
        for i, d in enumerate(data):
            lo, hi = np.percentile(d, [10, 90])
            ax.plot([lo, hi], [i, i], color="k", lw=1)
            ax.text(min(means[i] + 0.01, 0.98), i, f"{means[i]:.2f}", va="center", fontsize=7)
        ax.set_yticks(range(len(order)))
        ax.set_yticklabels(order if ax is axes[0] else [], fontsize=8)
        ax.invert_yaxis(); ax.set_xlim(0, 1.05); ax.set_title(titles[task], fontsize=9)
        ax.set_xlabel("balanced accuracy (mean; bar = 10th–90th pct of 50 folds)", fontsize=7)
    fig.tight_layout()
    for ext in ("png", "pdf"):
        fig.savefig(os.path.join(OUT, f"fig_case3.{ext}"), dpi=300)


if __name__ == "__main__":
    main()
