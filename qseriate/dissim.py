"""Dissimilarity matrices between assemblages."""
import numpy as np


def _arr(C):
    return np.asarray(getattr(C, "values", C), dtype=float)


def brainerd_robinson(C) -> np.ndarray:
    """Brainerd-Robinson dissimilarity on row percentages, in [0, 200]."""
    X = _arr(C)
    P = 100 * X / X.sum(1, keepdims=True)
    return np.abs(P[:, None, :] - P[None, :, :]).sum(-1)


def jaccard(C) -> np.ndarray:
    """Jaccard distance on presence/absence, in [0, 1]."""
    B = _arr(C) > 0
    inter = B.astype(float) @ B.T.astype(float)
    union = B.sum(1)[:, None] + B.sum(1)[None, :] - inter
    with np.errstate(invalid="ignore", divide="ignore"):
        D = 1 - np.where(union > 0, inter / union, 1.0)
    np.fill_diagonal(D, 0.0)
    return D


def chi2_distance(C) -> np.ndarray:
    """Chi-square distance between row profiles (the metric correspondence analysis uses)."""
    X = _arr(C)
    P = X / X.sum(1, keepdims=True)
    c = X.sum(0) / X.sum()
    diff = (P[:, None, :] - P[None, :, :]) ** 2 / c
    return np.sqrt(diff.sum(-1))


def default_dissimilarity(C, kind: str) -> np.ndarray:
    return jaccard(C) if kind == "incidence" else brainerd_robinson(C)


METRICS = {"brainerd_robinson": brainerd_robinson, "jaccard": jaccard, "chi2": chi2_distance}
