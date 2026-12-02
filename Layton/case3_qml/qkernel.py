"""Fidelity quantum kernel with the ZZ feature map (Havlicek et al. 2019), simulated exactly as a statevector.

For x in R^q (one qubit per feature), one layer of the feature map is  U(x) = D(x) H^{(x)q}, where D(x) is diagonal
in the computational basis with phase
        phi(z; x) = sum_j x_j s_j + sum_{j<k} (pi - x_j)(pi - x_k) s_j s_k ,   s_j = 1 - 2 z_j in {+1, -1},
i.e. exp(i x_j Z_j) on each qubit and exp(i (pi-x_j)(pi-x_k) Z_j Z_k) on every pair.  The state is
|psi(x)> = U(x)^reps |0...0>, and the kernel is k(x, y) = |<psi(x)|psi(y)>|^2.

`shots` > 0 replaces each off-diagonal kernel entry by a binomial estimate, as on hardware with the
compute-uncompute circuit (probability of measuring all zeros).
`check_against_pennylane()` builds the same circuit gate by gate in PennyLane and compares the states.
"""
import numpy as np


def _signs(q):
    z = (np.arange(2 ** q)[:, None] >> np.arange(q)[::-1]) & 1     # bit j of basis state, qubit 0 = most significant
    return 1 - 2 * z                                                # (2^q, q) array of +-1


def states(X, reps=2):
    X = np.asarray(X, float)
    n, q = X.shape
    S = _signs(q)
    iu = np.triu_indices(q, 1)
    pair_s = S[:, iu[0]] * S[:, iu[1]]                              # (2^q, q(q-1)/2)
    phase = X @ S.T + ((np.pi - X[:, iu[0]]) * (np.pi - X[:, iu[1]])) @ pair_s.T   # (n, 2^q)
    D = np.exp(1j * phase)
    psi = np.zeros((n, 2 ** q), complex)
    psi[:, 0] = 1.0
    for _ in range(reps):
        psi = _hadamard_all(psi, q) * D
    return psi


def _hadamard_all(psi, q):
    n = psi.shape[0]
    t = psi.reshape((n,) + (2,) * q)
    for ax in range(1, q + 1):
        a = np.take(t, 0, axis=ax); b = np.take(t, 1, axis=ax)
        t = np.stack([(a + b), (a - b)], axis=ax) / np.sqrt(2)
    return t.reshape(n, 2 ** q)


def kernel(XA, XB=None, reps=2, shots=0, rng=None):
    A = states(XA, reps)
    B = A if XB is None else states(XB, reps)
    K = np.abs(A.conj() @ B.T) ** 2
    if shots:
        rng = rng or np.random.default_rng(0)
        K = rng.binomial(shots, np.clip(K, 0, 1)) / shots
        if XB is None:
            K = np.triu(K, 1); K = K + K.T; np.fill_diagonal(K, 1.0)
    return K


def psd_project(K):
    w, V = np.linalg.eigh((K + K.T) / 2)
    return (V * np.clip(w, 0, None)) @ V.T


def check_against_pennylane(q=4, reps=2, n=5, seed=0):
    import pennylane as qml
    rng = np.random.default_rng(seed)
    X = rng.uniform(0, np.pi, (n, q))
    dev = qml.device("default.qubit", wires=q)

    @qml.qnode(dev)
    def circ(x):
        for _ in range(reps):
            for j in range(q):
                qml.Hadamard(j)
            for j in range(q):
                qml.RZ(-2 * x[j], j)                    # RZ(t) = exp(-i t Z / 2)  ->  exp(i x Z)
            for j in range(q):
                for k in range(j + 1, q):
                    qml.IsingZZ(-2 * (np.pi - x[j]) * (np.pi - x[k]), wires=[j, k])
        return qml.state()

    ours = states(X, reps)
    theirs = np.array([circ(x) for x in X])
    Ko = np.abs(ours.conj() @ ours.T) ** 2
    Kp = np.abs(theirs.conj() @ theirs.T) ** 2
    err = np.max(np.abs(Ko - Kp))
    assert err < 1e-10, err
    return err


if __name__ == "__main__":
    for q, r in ((2, 1), (3, 2), (4, 2), (6, 2)):
        print(f"q={q} reps={r}: max |K_ours - K_pennylane| = {check_against_pennylane(q, r):.1e}")
