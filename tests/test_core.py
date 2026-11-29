import itertools

import numpy as np
import pytest

from qseriate import classical, qubo
from qseriate.lns import qlns
from qseriate.subspace import energy_and_grad, evolve, perm_space


def rand_D(n, seed=0):
    rng = np.random.default_rng(seed)
    X = rng.random((n, 3))
    return np.abs(X[:, None] - X[None]).sum(-1)


def brute_force(D):
    best = min(itertools.permutations(range(len(D))), key=lambda o: classical.path_length(o, D))
    return classical.path_length(best, D)


@pytest.mark.parametrize("n", [3, 5, 7])
def test_held_karp_matches_brute_force(n):
    D = rand_D(n, n)
    order, L = classical.held_karp(D)
    assert sorted(order) == list(range(n))
    assert np.isclose(L, classical.path_length(order, D))
    assert np.isclose(L, brute_force(D))


def test_local_search_never_worse_and_valid():
    D = rand_D(25, 1)
    start = np.random.default_rng(0).permutation(25)
    o = classical.local_search(D, start)
    assert sorted(o) == list(range(25))
    assert classical.path_length(o, D) <= classical.path_length(start, D) + 1e-12


def test_local_search_reaches_optimum_on_small_cases():
    for s in range(5):
        D = rand_D(9, 10 + s)
        _, L = classical.multistart_local_search(D, restarts=30, seed=s)
        assert np.isclose(L, classical.held_karp(D)[1])


@pytest.mark.parametrize("n", [3, 4, 5])
def test_qubo_energy_equals_path_length_on_permutations(n):
    D = rand_D(n, 2)
    U, const, _ = qubo.seriation_qubo(D)
    for o in itertools.permutations(range(n)):
        e = qubo.qubo_energy(qubo.encode(o, n), U, const)[0]
        assert np.isclose(e, classical.path_length(o, D))


def test_qubo_penalises_invalid():
    n = 4
    D = rand_D(n, 3)
    U, const, _ = qubo.seriation_qubo(D)
    assert qubo.qubo_energy(np.zeros(n * n), U, const)[0] > 0


def test_subspace_partner_is_position_swap():
    sp = perm_space(5)
    for (t, u), idx in zip(sp.pairs, sp.partner):
        sw = sp.perms.copy()
        sw[:, [t, u]] = sw[:, [u, t]]
        assert (sp.perms[idx] == sw).all()


def test_subspace_mixer_alone_preserves_norm_and_uniformity():
    sp = perm_space(5)
    psi = evolve(sp, np.zeros(sp.N), [0.0, 0.0], [0.4, 1.1])
    assert np.isclose(np.linalg.norm(psi), 1)
    assert np.allclose(np.abs(psi) ** 2, 1 / sp.N)        # uniform state is a mixer eigenstate


def test_subspace_adjoint_gradient_matches_finite_differences():
    sp = perm_space(5)
    c = sp.costs(rand_D(5, 4))
    c = (c - c.min()) / np.ptp(c)
    x = np.array([0.7, 1.9, 0.3, 0.8])
    _, g = energy_and_grad(sp, c, x)
    eps = 1e-6
    fd = [(energy_and_grad(sp, c, x + eps * e)[0] - energy_and_grad(sp, c, x - eps * e)[0]) / (2 * eps)
          for e in np.eye(4)]
    assert np.allclose(g, fd, atol=1e-6)


def test_qlns_with_full_window_is_exact():
    D = rand_D(7, 5)
    order, _ = qlns(D, np.arange(7), k=7, solver="exact")
    assert np.isclose(classical.path_length(order, D), classical.held_karp(D)[1])


def test_qlns_never_increases_cost():
    D = rand_D(20, 6)
    start = np.random.default_rng(1).permutation(20)
    for solver in ["exact", "random", "qaoa"]:
        order, info = qlns(D, start, k=5, solver=solver, shots=16, p=1, max_sweeps=3)
        assert sorted(order) == list(range(20))
        assert np.all(np.diff(info["history"]) <= 1e-9)


# ---------------------------------------------------------------- objective family
from qseriate.objectives import OBJECTIVES, objective, solve_objective  # noqa: E402


@pytest.mark.parametrize("name", OBJECTIVES)
def test_qubo_matches_every_objective(name):
    n = 4
    D = rand_D(n, 7)
    U, const, _ = qubo.seriation_qubo(D, objective=name)
    for o in itertools.permutations(range(n)):
        assert np.isclose(qubo.qubo_energy(qubo.encode(o, n), U, const)[0], objective(o, D, name))


@pytest.mark.parametrize("name", OBJECTIVES)
def test_subspace_costs_match_objective(name):
    sp = perm_space(5)
    D = rand_D(5, 8)
    c = sp.costs(D, name)
    for r in [0, 17, 63, 119]:
        assert np.isclose(c[r], objective(sp.perms[r], D, name))


@pytest.mark.parametrize("name", OBJECTIVES)
def test_window_costs_differ_from_full_objective_by_a_constant(name):
    n, k, s = 11, 4, 3
    D = rand_D(n, 9)
    order = np.random.default_rng(2).permutation(n)
    sp = perm_space(k)
    c = sp.window_costs(D, order, s, name)
    full = []
    for r in range(sp.N):
        o = order.copy()
        o[s:s + k] = order[s:s + k][sp.perms[r]]
        full.append(objective(o, D, name))
    assert np.allclose(np.asarray(full) - c, full[0] - c[0])


def test_solve_objective_is_exact_for_path_and_good_for_inertia():
    D = rand_D(8, 10)
    assert np.isclose(objective(solve_objective(D, "path"), D, "path"), classical.held_karp(D)[1])
    best = min(objective(o, D, "inertia") for o in itertools.permutations(range(8)))
    assert np.isclose(objective(solve_objective(D, "inertia", restarts=50), D, "inertia"), best)


# ---------------------------------------------------------------- cost-fair Q-LNS (v0.3)
from qseriate.subspace import fixed_angle_probs, train_shared_angles, train_xy  # noqa: E402


def _rand_D(n, seed):
    X = np.random.default_rng(seed).random((n, 5))
    return np.abs(X[:, None] - X[None]).sum(-1)


def test_training_reports_expectation_evaluations():
    sp = perm_space(4)
    out = train_xy(sp, sp.costs(_rand_D(4, 0), "inertia"), p_max=2, maxiter=10, grid=4)
    assert out[0]["evals"] >= 16 + out[0]["nfev"] * 5
    assert out[1]["evals"] == out[0]["evals"] + out[1]["nfev"] * 9


def test_shared_angles_beat_uniform_on_unseen_problem():
    sp = perm_space(5)
    train = [sp.costs(_rand_D(5, s), "inertia") for s in range(6)]
    params, evals = train_shared_angles(sp, train, p=2, grid=6, maxiter=50)
    assert len(params) == 4 and evals > 0
    c = sp.costs(_rand_D(5, 99), "inertia")
    probs = fixed_angle_probs(sp, c, params)
    assert np.isclose(probs.sum(), 1)
    cn = (c - c.min()) / np.ptp(c)
    assert probs @ cn < cn.mean()                       # transferred angles beat a uniform guess


@pytest.mark.parametrize("solver", ["local", "qaoa_fixed"])
def test_new_window_solvers_never_increase_cost_and_count_budget(solver):
    D = _rand_D(9, 3)
    sp = perm_space(5)
    params = train_shared_angles(sp, [sp.costs(_rand_D(5, s), "inertia") for s in range(3)], p=1, grid=4,
                                 maxiter=20)[0] if solver == "qaoa_fixed" else None
    start = np.random.default_rng(1).permutation(9)
    order, info = qlns(D, start, k=5, solver=solver, shots=16, p=1, objective="inertia", params=params)
    assert sorted(order) == list(range(9))
    assert objective(order, D, "inertia") <= objective(start, D, "inertia") + 1e-9
    assert info["budget_total"] == info["windows"] * 16 and info["train_evals"] == 0


def test_trained_qaoa_budget_includes_training():
    D = _rand_D(7, 4)
    _, info = qlns(D, np.arange(7), k=5, solver="qaoa", shots=8, p=1, objective="inertia", max_sweeps=1)
    assert info["train_evals"] > 0
    assert info["budget_total"] == info["windows"] * 8 + info["train_evals"] * 100


# ---------------------------------------------------------------- stronger baselines (v0.4)
from qseriate import grover  # noqa: E402
from qseriate.objectives import perm_sa  # noqa: E402


def test_grover_mixer_preserves_norm_and_is_identity_at_beta_zero():
    sp = perm_space(5)
    c = sp.costs(_rand_D(5, 1), "inertia")
    psi = grover.evolve(sp, c, [0.7], [1.3])
    assert np.isclose(np.vdot(psi, psi).real, 1)
    psi0 = grover.evolve(sp, c, [0.0], [0.0])
    assert np.allclose(np.abs(psi0) ** 2, 1 / sp.N)


def test_grover_probabilities_depend_only_on_cost_value():
    sp = perm_space(5)
    c = np.round(sp.costs(_rand_D(5, 2), "path"), 6)
    probs = grover.fixed_angle_probs(sp, c, np.array([1.1, 0.4, 2.0, 0.9]))
    for v in np.unique(c):
        assert np.ptp(probs[c == v]) < 1e-12


def test_grover_training_beats_uniform():
    sp = perm_space(5)
    c = sp.costs(_rand_D(5, 3), "inertia")
    out = grover.train(sp, c, p_max=2, maxiter=50, grid=6)
    opt = np.isclose(c, c.min())
    assert out[-1]["probs"][opt].sum() > opt.mean()


@pytest.mark.parametrize("solver", ["sa", "steepest", "grover_fixed"])
def test_baseline_window_solvers_valid_and_monotone(solver):
    D = _rand_D(10, 5)
    sp = perm_space(5)
    params = grover.train_shared(sp, [sp.costs(_rand_D(5, s), "inertia") for s in range(3)], p=1, grid=4,
                                 maxiter=20) if solver == "grover_fixed" else None
    start = np.random.default_rng(2).permutation(10)
    order, info = qlns(D, start, k=5, solver=solver, shots=32, objective="inertia", params=params)
    assert sorted(order) == list(range(10))
    assert np.all(np.diff(info["history"]) <= 1e-9)
    assert info["budget_total"] == info["windows"] * 32


def test_steepest_respects_budget_and_finds_window_local_minimum():
    sp = perm_space(5)
    c = sp.costs(_rand_D(5, 6), "inertia")
    from qseriate.lns import _steepest
    j = _steepest(sp, c, 10_000)
    assert all(c[idx[j]] >= c[j] for idx in sp.partner)


def test_perm_sa_matches_exact_optimum_on_small_instances():
    for s in range(3):
        D = _rand_D(8, 10 + s)
        best = min(objective(np.array(p), D, "inertia") for p in itertools.permutations(range(8)))
        assert np.isclose(objective(perm_sa(D, "inertia", sweeps=200, restarts=3, seed=s), D, "inertia"), best)


# ---------------------------------------------------------------- landscape statistics (v0.5)
from qseriate import landscape  # noqa: E402


def _cycles(p):
    seen, c = set(), 0
    for i in range(len(p)):
        if i not in seen:
            c += 1
            while i not in seen:
                seen.add(i); i = p[i]
    return c


def test_swap_distance_equals_cayley_distance():
    sp = perm_space(5)
    d = landscape.swap_distance(sp, np.array([0]))                 # from the identity
    assert all(d[j] == 5 - _cycles(list(sp.perms[j])) for j in range(sp.N))


def test_landscape_stats_ranges():
    sp = perm_space(6)
    s = landscape.stats(sp, sp.costs(_rand_D(6, 8), "inertia"))
    assert -1 <= s["fdc"] <= 1 and -1 <= s["autocorr"] <= 1
    assert 0 < s["local_min_frac"] <= 1 and s["n_optima"] >= 2      # reversal symmetry: >= 2 optima


# ---------------------------------------------------------------- Qiskit hardware circuit (v0.6)
def test_qiskit_xy_circuit_matches_subspace_simulator_from_basis_start():
    pytest.importorskip("qiskit")
    import math
    from qiskit.quantum_info import Statevector
    from qseriate import hardware
    from qseriate.subspace import _mix
    n, name = 4, "inertia"
    D = _rand_D(n, 21)
    h, J, vals = hardware.objective_ising(D, n, name)
    start = np.array([2, 0, 3, 1])
    qc, prm = hardware.xy_qaoa_circuit(n, h, J, 2, start)
    x = np.array([0.7, 1.9, 0.4, 1.1])
    pr = Statevector(qc.assign_parameters(dict(zip(prm, x)))).probabilities_dict()
    dist, invalid = hardware.order_distribution(pr, n)
    assert invalid < 1e-10                                          # noise-free: never leaves valid orderings
    sp = perm_space(n)                                              # same evolution in the n!-dim subspace
    cn = (sp.costs(D, name) - vals.min()) / np.ptp(vals)
    psi = np.zeros(sp.N, complex)
    psi[[k for k, q in enumerate(sp.perms) if (q == start).all()][0]] = 1
    for g, b in zip(x[:2], x[2:]):
        psi *= np.exp(-1j * g * cn)
        for idx in sp.partner:
            _mix(psi, idx, math.cos(b), math.sin(b))
    ref = {tuple(int(v) for v in sp.perms[k]): abs(psi[k]) ** 2 for k in range(sp.N)}
    assert max(abs(dist.get(o, 0) - ref[o]) for o in ref) < 1e-8
