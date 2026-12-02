"""Shared helpers for Case 2: copper-chloride models of 'bronze disease' chemistry.

Systems
  * CuCl        diatomic copper(I) chloride, the molecular unit of nantokite (CuCl), the chloride phase that drives
                cyclic 'bronze disease' corrosion of archaeological copper alloys
  * CuCl4^2-    tetrachlorocuprate(II), a Cu(II) chloro-complex, as a model of Cu(II) chloride corrosion chemistry
                (open shell, doublet)

Active-space integrals come from PySCF (CASCI on RHF/ROHF orbitals). They are converted into PennyLane's
convention and checked: the lowest eigenvalue of the qubit Hamiltonian in the right particle sector must equal the
PySCF CASCI energy (see `check_conversion`).
"""
import numpy as np
from pyscf import ao2mo, gto, mcscf, scf

ANGSTROM = 1.0


def cucl(r=2.05, basis="def2-svp"):
    """CuCl at Cu-Cl distance r (angstrom); r_e of gas-phase CuCl is about 2.05 angstrom."""
    return gto.M(atom=f"Cu 0 0 0; Cl 0 0 {r}", basis=basis, charge=0, spin=0, verbose=0)


def cucl4(basis="def2-svp", r=2.25, flatten_deg=30.0):
    """[CuCl4]2-, D2d: Cl atoms at distance r, flattened from tetrahedral towards square planar by `flatten_deg`."""
    t = np.deg2rad(54.7356 + flatten_deg / 2)          # polar angle of the Cl atoms from the S4 axis
    atoms = ["Cu 0 0 0"]
    for k, phi in enumerate((0, 90, 180, 270)):
        z = r * np.cos(t) * (1 if k % 2 == 0 else -1)
        x, y = r * np.sin(t) * np.cos(np.deg2rad(phi)), r * np.sin(t) * np.sin(np.deg2rad(phi))
        atoms.append(f"Cl {x:.6f} {y:.6f} {z:.6f}")
    return gto.M(atom="; ".join(atoms), basis=basis, charge=-2, spin=1, verbose=0)


def mean_field(mol):
    mf = scf.RHF(mol) if mol.spin == 0 else scf.ROHF(mol)
    mf.conv_tol = 1e-10
    mf.max_cycle = 200
    mf.kernel()
    if not mf.converged:
        mf = mf.newton().run()
    return mf


def active_integrals(mf, ncas, nelecas):
    """Core energy, one- and two-electron (chemist notation, spatial) integrals in a CAS(nelecas, ncas)
    built from the canonical orbitals around the Fermi level."""
    mc = mcscf.CASCI(mf, ncas, nelecas)
    h1, ecore = mc.get_h1eff()
    eri = ao2mo.restore(1, mc.get_h2eff(), ncas)
    return ecore, h1, eri, mc


def casci_energy(mf, ncas, nelecas):
    mc = mcscf.CASCI(mf, ncas, nelecas)
    mc.verbose = 0
    return mc.kernel()[0]


def to_pennylane(ecore, h1, eri):
    """PennyLane's fermionic_observable uses two[p,q,r,s] multiplying a+_p a+_q a_r a_s with a 1/2 prefactor,
    i.e. two[p,q,r,s] = (ps|qr) in chemist notation."""
    import pennylane as qml
    two = np.asarray(eri).transpose(0, 2, 3, 1)
    fs = qml.qchem.fermionic_observable(np.array([ecore]), np.asarray(h1), two)
    return qml.qchem.qubit_observable(fs), two


def sector_ground_energy(H, n_qubits, n_electrons, n_up_minus_down=0):
    """Lowest eigenvalue of H restricted to fixed electron number and S_z (Jordan-Wigner, interleaved spins)."""
    from scipy.sparse.linalg import eigsh
    M = H.sparse_matrix(wire_order=range(n_qubits)).tocsr()
    idx = []
    for b in range(2 ** n_qubits):
        bits = [(b >> (n_qubits - 1 - q)) & 1 for q in range(n_qubits)]
        up, dn = sum(bits[0::2]), sum(bits[1::2])
        if up + dn == n_electrons and up - dn == n_up_minus_down:
            idx.append(b)
    sub = M[idx][:, idx]
    if sub.shape[0] < 50:
        return float(np.linalg.eigvalsh(sub.toarray())[0])
    return float(eigsh(sub, k=1, which="SA")[0][0])


def check_conversion():
    mol = cucl(2.05, "sto-3g")
    mf = mean_field(mol)
    ecore, h1, eri, _ = active_integrals(mf, 4, 4)
    H, _ = to_pennylane(ecore, h1, eri)
    e_qubit = sector_ground_energy(H, 8, 4)
    e_pyscf = casci_energy(mf, 4, 4)
    print(f"CuCl/STO-3G CAS(4,4): qubit Hamiltonian {e_qubit:.10f}  PySCF CASCI {e_pyscf:.10f}  "
          f"diff {abs(e_qubit - e_pyscf):.1e}")
    assert abs(e_qubit - e_pyscf) < 1e-8


if __name__ == "__main__":
    check_conversion()
