"""E9: XY-QAOA compiled for real IBM devices.

Default (offline): transpile to the IBM Fez layout (Heron r2, native CZ) and sample with that device's
calibrated noise model (qiskit-aer + qiskit_ibm_runtime FakeFez).  Sub-problems: the same 4-assemblage picks as
E3/E4 (n = 4, 16 qubits) and a 3-assemblage version (n = 3, 9 qubits), inertia criterion, angles trained
noise-free on the exact statevector, start state = the rows' given (shuffled) order.

Real hardware (optional, needs your own IBM Quantum account saved with QiskitRuntimeService.save_account):
    python e9_hardware.py --ibm ibm_fez         # runs the same transpiled circuits with SamplerV2
Results are written to results/e9_hardware[_<backend>].csv.
"""
import argparse
from math import factorial

import numpy as np
import pandas as pd
from common import SEED, data, prepare, save
from qiskit import transpile

from qseriate import hardware

DATASETS = ["compiegne", "merzbach", "boves", "nelson"]
OBJ, SHOTS = "inertia", 1024


def subproblems():
    for key in DATASETS:
        sub, D = prepare(data.load(key))
        chrono = np.argsort(sub.true_rank, kind="stable")
        for n in (3, 4):
            pick = np.random.default_rng(SEED).permutation(chrono[np.linspace(0, sub.n - 1, n).round().astype(int)])
            yield key, n, D[np.ix_(pick, pick)]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--ibm", default=None, help="real IBM backend name, e.g. ibm_fez (uses your saved account)")
    ap.add_argument("--shots", type=int, default=SHOTS)
    args = ap.parse_args()

    if args.ibm:
        from qiskit_ibm_runtime import QiskitRuntimeService, SamplerV2
        backend = QiskitRuntimeService().backend(args.ibm)
        run = lambda tq: SamplerV2(mode=backend).run([tq], shots=args.shots).result()[0].data.meas.get_counts()  # noqa: E731
        tag = args.ibm
    else:
        from qiskit_aer import AerSimulator
        from qiskit_ibm_runtime.fake_provider import FakeFez
        backend = FakeFez()
        sim = AerSimulator.from_backend(backend)
        run = lambda tq: sim.run(tq, shots=args.shots, seed_simulator=SEED).result().get_counts()  # noqa: E731
        tag = "fake_fez"

    rows = []
    for key, n, Ds in subproblems():
        h, J, vals = hardware.objective_ising(Ds, n, OBJ)
        for p in ((1, 2) if n == 3 else (1,)):
            qc, prm = hardware.xy_qaoa_circuit(n, h, J, p, np.arange(n))
            x, _ = hardware.train(qc, prm, n, vals, p)
            bound = qc.assign_parameters(dict(zip(prm, x)))
            from qiskit.quantum_info import Statevector
            ideal = hardware.summarise(*hardware.order_distribution(Statevector(bound).probabilities_dict(), n), Ds, OBJ)
            meas = bound.copy()
            meas.measure_all()
            tq = transpile(meas, backend=backend, optimization_level=3, seed_transpiler=SEED)
            ops = tq.count_ops()
            noisy = hardware.summarise(*hardware.order_distribution(run(tq), n), Ds, OBJ)
            rows.append(dict(backend=tag, dataset=key, n=n, qubits=n * n, p=p, shots=args.shots,
                             two_qubit_gates=int(sum(v for k, v in ops.items() if k in ("cz", "ecr", "cx"))),
                             depth=tq.depth(), ideal_P_optimal=ideal["P_optimal"],
                             **{f"device_{k}": v for k, v in noisy.items()},
                             random_valid_P_optimal=2 / factorial(n),
                             uniform_bitstring_P_valid=factorial(n) / 2 ** (n * n),
                             gammas=list(np.round(x[:p], 4)), betas=list(np.round(x[p:], 4))))
            print(key, n, p, {k: round(v, 4) if isinstance(v, float) else v for k, v in rows[-1].items()
                              if k.startswith(("device", "ideal", "two"))}, flush=True)
    save(pd.DataFrame(rows), "e9_hardware" + ("" if tag == "fake_fez" else f"_{tag}"))


if __name__ == "__main__":
    main()
