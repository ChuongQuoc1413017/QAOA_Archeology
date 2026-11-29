"""E4: gate-level noise (Pauli trajectories) at n = 4, and a calibrated error-budget model for n = 5-10."""
import numpy as np
import pandas as pd
from common import RESULTS, SEED, classical, data, prepare, save

from qseriate import gate
from qseriate.qubo import decode, qubo_energy

P2_LEVELS = [0.0, 1e-4, 3e-4, 1e-3, 3e-3]
N_TRAJ = 160


def trajectories():
    rng = np.random.default_rng(11)
    rows = []
    for key in ["nelson", "merzbach"]:
        sub, D = prepare(data.load(key))
        chrono = np.argsort(sub.true_rank, kind="stable")
        pick = np.random.default_rng(SEED).permutation(chrono[np.linspace(0, sub.n - 1, 4).round().astype(int)])
        Ds = D[np.ix_(pick, pick)]
        opt_len = classical.held_karp(Ds)[1]
        _, trained = gate.run_mixer_comparison(Ds, opt_len)
        B = gate.all_bitstrings(16)
        for (mixer, p), tr in trained.items():
            ops = gate.compile_native(tr["tape"])
            n_cnot = sum(op.name == "CNOT" for op in ops)
            n_1q = sum(len(op.wires) == 1 for op in ops)
            E = qubo_energy(B, tr["U_path"], 0.0)
            valid = np.array([decode(b, 4)[1] for b in B])
            opt = valid & np.isclose(E, opt_len)
            for p2 in P2_LEVELS:
                T = tr["P_ideal"][None] if p2 == 0 else gate.noisy_trajectories(ops, p2, tr["P_ideal"], N_TRAJ, rng, 16)
                T = gate.readout_noise(T, min(5 * p2, 0.02), 16)
                P = T.mean(0)
                se = (lambda m: T[:, m].sum(1).std(ddof=1) / np.sqrt(len(T))) if len(T) > 1 else (lambda m: 0.0)
                rows.append(dict(dataset=key, mixer=mixer, p=p, p2=p2, cnots=n_cnot, one_qubit=n_1q,
                                 P_valid=P[valid].sum(), P_valid_se=se(valid), P_optimal=P[opt].sum(),
                                 P_optimal_se=se(opt), P_optimal_given_valid=P[opt].sum() / max(P[valid].sum(), 1e-12),
                                 P_optimal_ideal=tr["P_ideal"][opt].sum()))
        print(key, "noise done")
    df = pd.DataFrame(rows)
    save(df, "e4_noise_trajectories_n4")
    return df


def error_budget(traj: pd.DataFrame):
    """P_raw(p2) ~ P_ideal * exp(-lambda * p2 * CNOTs).  lambda is fitted on the n = 4 XY trajectories,
    then used with the subspace P_optimal (E3) to predict the break-even p2 for each full dataset."""
    xy = traj[(traj.mixer == "XY") & (traj.p2 > 0) & (traj.P_optimal > 0)]
    x = xy.p2 * xy.cnots
    y = -np.log(xy.P_optimal / xy.P_optimal_ideal)
    lam = float((x * y).sum() / (x * x).sum())                    # least squares through the origin
    full = pd.read_csv(RESULTS / "e3_xyqaoa_full_datasets.csv")
    full["break_even_p2"] = np.log(full.P_optimal / full.random_valid) / (lam * full.cnots)
    full["lambda_fitted"] = lam
    save(full[["dataset", "n", "qubits", "p", "cnots", "P_optimal", "random_valid", "enrichment",
               "break_even_p2", "lambda_fitted"]], "e4_error_budget")


if __name__ == "__main__":
    error_budget(trajectories())
