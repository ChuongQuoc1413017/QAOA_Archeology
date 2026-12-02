p = "build_summary.py"
s = open(p).read()
a = s.index("# Case 2\n"); b = s.index("# Case 3\n")
new = '''# Case 2
q = pd.read_csv(os.path.join(C2R, "resource_estimate.csv")); q = q[q.determinants > 100]
ax = axes[1]
for (name, g), m in zip(q.groupby("system"), ("o", "s")):
    ax.semilogy(g.n_orbitals, g.determinants, m + "-", color="#2a7f62", label=f"{name}: determinants for exact CI")
    for _, r in g[g.beyond_exact_classical].iterrows():
        hrs = r.qpe_days_tau10us * 24
        ax.annotate(f"QPE {hrs:.0f} h" if hrs < 48 else f"QPE {hrs/24:.1f} d", (r.n_orbitals, r.determinants),
                    textcoords="offset points", xytext=(-48 if name == "CuCl" else 6, 4), fontsize=7, color="#7b5ea7")
ax.axhline(9.1e11, color="#c0392b", lw=1); ax.text(9, 3e12, "largest exact CI ever, (24e,24o)", fontsize=7, color="#c0392b")
ax.set_xlabel("active orbitals"); ax.set_ylabel("determinants (exact classical CI)")
ax.set_title("Case 2 · bronze-disease chemistry\\nbeyond the exact-CI wall, QPE needs hours to days (10 µs/Toffoli)", fontsize=9)
ax.legend(fontsize=7, frameon=False, loc="upper left")

'''
open(p, "w").write(s[:a] + new + s[b:])
print("patched")
