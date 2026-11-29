"""The exact subspace simulator must reproduce the PennyLane gate-level XY-QAOA circuit."""
import numpy as np
import pytest

pennylane = pytest.importorskip("pennylane")

from pennylane import numpy as pnp  # noqa: E402

from qseriate import gate  # noqa: E402
from qseriate.qubo import decode, seriation_qubo  # noqa: E402
from qseriate.subspace import evolve, perm_space  # noqa: E402


def test_swap_gate_block():
    import pennylane as qml
    blk = qml.matrix(lambda: gate.swap_mixer_gate(0.3, (0, 1, 2, 3)), wire_order=[0, 1, 2, 3])()[np.ix_([12, 3], [12, 3])]
    assert np.allclose(blk, [[np.cos(0.3), -1j * np.sin(0.3)], [-1j * np.sin(0.3), np.cos(0.3)]])


def test_subspace_equals_gate_level_circuit_n4():
    n = 4
    rng = np.random.default_rng(0)
    X = rng.random((n, 3))
    D = np.abs(X[:, None] - X[None]).sum(-1)
    U, _, _ = seriation_qubo(D, A=0.0)
    _, probs, scale = gate.make_qaoa(U, 0.0, mixer="xy", n=n)
    params = np.array([[0.8, 0.3], [0.5, 1.2]])                  # p = 2, arbitrary angles
    P_gate = np.array(probs(pnp.array(params)))
    B = gate.all_bitstrings(n * n)
    sp = perm_space(n)
    psi = evolve(sp, sp.costs(D) / scale, params[0], params[1])
    P_sub = np.abs(psi) ** 2
    lookup = {tuple(p): k for k, p in enumerate(sp.perms.tolist())}
    P_map = np.zeros(sp.N)
    for b, pr in zip(B, P_gate):
        order, ok = decode(b, n)
        if ok:
            P_map[lookup[tuple(int(v) for v in order)]] = pr
        else:
            assert pr < 1e-12                                     # never leaves the valid subspace
    assert np.allclose(P_map, P_sub, atol=1e-10)
