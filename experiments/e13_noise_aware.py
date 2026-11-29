"""E13: noise-free vs noise-aware training (review follow-up).

n = 3 sub-problems of Merzbach and Nelson (the E9 picks), inertia criterion, hardware start state (one valid
ordering), depth p = 1, 2.  Noise: the E4 gate model (depolarising p2 on CNOT, p2/10 on single-qubit gates,
readout flips 5 p2), all-to-all connectivity, simulated exactly as a density matrix (qiskit-aer).

* noise-free training  -> angles from the exact statevector (as in E9), then evaluated under noise;
* noise-aware training -> the same objective (mean scaled cost of the valid outcomes, i.e. post-selected)
                          minimised directly under noise with COBYLA, started from the noise-free angles.
Both are reported raw and post-selected, against the random-valid baseline 2/3! = 1/3.
"""
import itertools

import numpy as np
import pandas as pd
from common import SEED, data, prepare, save
from qiskit import transpile
from qiskit_aer import AerSimulator
from qiskit_aer.noise import NoiseModel, ReadoutError, depolarizing_error
from scipy.optimize import minimize

from qseriate import hardware

SHOTS = 200_000
P2S = (1e-3, 3e-3)


def noise_model(p2):
    nm = NoiseModel()
    nm.add_all_qubit_quantum_error(depolarizing_error(p2, 2), ["cx"])
    nm.add_all_qubit_quantum_error(depolarizing_error(p2 / 10, 1), ["sx", "x"])
    q = min(5 * p2, 0.02)
    nm.add_all_qubit_readout_error(ReadoutError([[1 - q, q], [q, 1 - q]]))
    return nm


def picks():
    for key in ["merzbach", "nelson"]:
        sub, D = prepare(data.load(key))
        chrono = np.argsort(sub.true_rank, kind="stable")
        pick = np.random.default_rng(SEED).permutation(chrono[np.linspace(0, sub.n - 1, 3).round().astype(int)])
        yield key, D[np.ix_(pick, pick)]


def main():
    rows = []
    for key, Ds in picks():
        n = 3
        h, J, vals = hardware.objective_ising(Ds, n, "inertia")
        cn = {o: (v - vals.min()) / np.ptp(vals) for o, v in zip(itertools.permutations(range(n)), vals)}
        for p in (1, 2):
            qc, prm = hardware.xy_qaoa_circuit(n, h, J, p, np.arange(n))
            x_nf, _ = hardware.train(qc, prm, n, vals, p)
            meas = qc.copy()
            meas.measure_all()
            tq = transpile(meas, basis_gates=["cx", "rz", "sx", "x"], optimization_level=1, seed_transpiler=SEED)
            order = [next(q for q in tq.parameters if q.name == r.name) for r in prm]
            for p2 in P2S:
                sim = AerSimulator(method="density_matrix", noise_model=noise_model(p2))

                def dist(x):
                    counts = sim.run(tq.assign_parameters(dict(zip(order, x))), shots=SHOTS,
                                     seed_simulator=SEED).result().get_counts()
                    return hardware.order_distribution(counts, n)

                def loss(x):
                    d, inv = dist(x)
                    tot = sum(d.values())
                    return sum(w * cn[o] for o, w in d.items()) / tot if tot else 1.0

                res = minimize(loss, x_nf, method="COBYLA", options=dict(maxiter=40, rhobeg=0.3))
                for label, x in (("noise-free training", x_nf), ("noise-aware training", res.x)):
                    s = hardware.summarise(*dist(x), Ds, "inertia")
                    rows.append(dict(dataset=key, n=n, p=p, p2=p2, training=label, cnots=tq.count_ops().get("cx", 0),
                                     **s, random_valid=1 / 3, evals=int(res.nfev) if "aware" in label else 0,
                                     params=list(np.round(x, 4))))
                    print(key, p, p2, label, {k: round(v, 4) for k, v in s.items()}, flush=True)
    save(pd.DataFrame(rows), "e13_noise_aware")


if __name__ == "__main__":
    main()
