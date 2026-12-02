"""Figure for Case 3 from results/fold_scores.csv and results/fold_scores_extended_bandwidth.csv."""
import os

import numpy as np
import pandas as pd

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "results")


def main():
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    df = pd.concat([pd.read_csv(os.path.join(OUT, "fold_scores.csv")),
                    pd.read_csv(os.path.join(OUT, "fold_scores_extended_bandwidth.csv"))], ignore_index=True)
    order = ["Majority class", "LDA", "Logistic regression", "k-NN", "Random forest", "RBF-SVM",
             "Quantum kernel SVM", "Quantum kernel SVM (1024 shots)", "Quantum kernel SVM (extended bandwidth grid)"]
    labels = order[:6] + ["Quantum kernel SVM (exact)", "Quantum kernel SVM (1024 shots)",
                          "Quantum kernel SVM (extended grid)"]
    colors = ["0.75"] * 5 + ["0.45", "#7b5ea7", "#b9a3d6", "#4b2c7a"]
    titles = {"pottery_region": "Romano-British pottery → region (n = 48)",
              "glass_site": "Romano-British glass → furnace site (n = 105)",
              "trb_form": "TRB vessels → form (n = 118)"}
    fig, axes = plt.subplots(1, 3, figsize=(13, 4.2), sharex=True)
    for ax, task in zip(axes, titles):
        g = df[df.task == task]
        data = [g[g.model == m].bal_acc.to_numpy() for m in order]
        means = [d.mean() for d in data]
        ax.barh(range(len(order)), means, color=colors)
        for i, d in enumerate(data):
            lo, hi = np.percentile(d, [10, 90])
            ax.plot([lo, hi], [i, i], color="k", lw=0.8)
            ax.text(0.02, i, f"{means[i]:.2f}", va="center", fontsize=7, color="white" if i in (5, 6, 8) else "k")
        ax.set_yticks(range(len(order)))
        ax.set_yticklabels(labels if ax is axes[0] else [], fontsize=8)
        ax.invert_yaxis(); ax.set_xlim(0, 1.0); ax.set_title(titles[task], fontsize=9)
        ax.set_xlabel("balanced accuracy: mean, line = 10th–90th percentile of 50 test folds", fontsize=7)
    fig.tight_layout()
    for ext in ("png", "pdf"):
        fig.savefig(os.path.join(OUT, f"fig_case3.{ext}"), dpi=300)


if __name__ == "__main__":
    main()
