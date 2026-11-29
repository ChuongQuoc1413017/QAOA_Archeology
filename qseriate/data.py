"""Real, published seriation datasets fetched from CRAN at fixed versions (SHA-256 verified).

Every loader returns a :class:`Dataset`.  ``true_rank`` is an ordinal chronology for the rows
(larger = younger; ties allowed) or ``None`` for application datasets without ground truth.
"""
from __future__ import annotations

import hashlib
import re
import tarfile
import urllib.request
from dataclasses import dataclass, field
from pathlib import Path

import numpy as np
import pandas as pd

DATA_DIR = Path(__file__).resolve().parent.parent / "data" / "raw"

CRAN_PACKAGES = {
    "archdata": ("1.2-1", "0d4ce88284fbfd1e1e95675bdc9c4e81b63087e8283997dbe711dbd6137550b5"),
    "folio": ("1.5.1", "0d14623129d29694f39853b89940d5bad9c45629d14d9d4b65f20449cacffd94"),
}


@dataclass
class Dataset:
    key: str
    name: str
    region: str
    period: str
    counts: pd.DataFrame            # rows = assemblages, columns = types
    kind: str                       # "counts" or "incidence"
    truth: str                      # description of the ground truth, or "none"
    citation: str
    true_rank: np.ndarray | None = None
    extra: dict = field(default_factory=dict)

    @property
    def n(self) -> int:
        return len(self.counts)

    def subset(self, rows) -> "Dataset":
        rows = np.asarray(rows)
        C = self.counts.iloc[rows]
        C = C.loc[:, C.sum(0) > 0]
        tr = None if self.true_rank is None else np.asarray(self.true_rank)[rows]
        return Dataset(self.key, self.name, self.region, self.period, C, self.kind, self.truth,
                       self.citation, tr, dict(self.extra))


# --------------------------------------------------------------------------- download
def fetch_package(pkg: str, data_dir: Path = DATA_DIR) -> Path:
    version, sha = CRAN_PACKAGES[pkg]
    data_dir.mkdir(parents=True, exist_ok=True)
    fname = f"{pkg}_{version}.tar.gz"
    path = data_dir / fname
    if not path.exists():
        urls = [f"https://cran.r-project.org/src/contrib/{fname}",
                f"https://cran.r-project.org/src/contrib/Archive/{pkg}/{fname}"]
        for url in urls:
            try:
                with urllib.request.urlopen(url, timeout=60) as r:
                    path.write_bytes(r.read())
                break
            except Exception:  # noqa: BLE001 - try the archive URL next
                continue
        else:
            raise RuntimeError(f"could not download {fname} from CRAN")
    digest = hashlib.sha256(path.read_bytes()).hexdigest()
    if digest != sha:
        raise ValueError(f"SHA-256 mismatch for {fname}: {digest}")
    return path


def _member_bytes(pkg: str, member: str) -> bytes:
    with tarfile.open(fetch_package(pkg), "r:gz") as tf:
        return tf.extractfile(f"{pkg}/{member}").read()


def read_rda(pkg: str, obj: str) -> pd.DataFrame:
    import pyreadr
    out = DATA_DIR / "extracted" / f"{pkg}_{obj}.rda"
    out.parent.mkdir(parents=True, exist_ok=True)
    if not out.exists():
        out.write_bytes(_member_bytes(pkg, f"data/{obj}.rda"))
    return pyreadr.read_r(str(out))[obj]


# --------------------------------------------------------------------------- loaders
def _drop_empty(C: pd.DataFrame) -> pd.DataFrame:
    C = C.loc[C.sum(1) > 0]
    return C.loc[:, C.sum(0) > 0]


def nelson() -> Dataset:
    d = read_rda("archdata", "Nelson")
    d.index = [f"L{int(x)}" for x in d["Depth"]]
    # Conventional analysis excludes the long-lived utility Corrugated ware (Carlson 2017).
    C = d.drop(columns=["Depth", "Corrugated"]).astype(float)
    return Dataset("nelson", "Nelson (1916)", "New Mexico, USA", "CE 1350-1680", C, "counts",
                   "stratigraphy (1-ft levels)", "Nelson 1916, Am. Anthropol. 18(2)",
                   true_rank=-d["Depth"].to_numpy(float))            # deeper = older


def merzbach() -> Dataset:
    d = read_rda("folio", "merzbach").astype(float)
    d.index = [str(i) for i in d.index]
    C = d.loc[:, d.sum(0) > 0]
    return Dataset("merzbach", "Merzbach (Crema et al. 2016)", "Rhineland, Germany", "Linearbandkeramik",
                   C, "counts", "house-generation phases VII-XIV", "Crema et al. 2016, Sci. Rep. 6:39122",
                   true_rank=np.arange(len(C), dtype=float))


def compiegne() -> Dataset:
    d = read_rda("folio", "compiegne").astype(float)
    d.index = [f"P{i + 1}" for i in range(len(d))]
    return Dataset("compiegne", "Compiegne (Lacroix 1997)", "Oise, France", "medieval", _drop_empty(d),
                   "counts", "stratified periods 1-5", "Lacroix 1997, Rev. archeol. Picardie 13",
                   true_rank=np.arange(len(d), dtype=float))


def boves() -> Dataset:
    d = read_rda("folio", "boves").astype(float)
    d.index = [str(i) for i in d.index]
    chron = ["1", "2a", "2b", "3", "4", "5", "6", "7"]
    return Dataset("boves", "Boves (Racinet 2002)", "Somme, France", "10th-18th c.", _drop_empty(d), "counts",
                   "dated castle periods", "Racinet 2002, Rev. archeol. Picardie n. sp. 20",
                   true_rank=np.array([chron.index(i) for i in d.index], dtype=float))


def bornholm() -> Dataset:
    d = read_rda("archdata", "Bornholm")
    X = (d.iloc[:, 3:].astype(float) > 0).astype(float)
    X.index = [f"{s} ({int(k)})" for s, k in zip(d["Site"], d["Number"])]
    keep = X.sum(1) > 0
    periods = ["1a", "1b", "2a", "2b", "2c", "3a", "3b"]
    tr = np.array([periods.index(str(p)) for p in d["Period"]], dtype=float)[keep.to_numpy()]
    X = X.loc[keep]
    return Dataset("bornholm", "Bornholm (Nielsen 1988)", "Bornholm, Denmark", "CE 550-800",
                   X.loc[:, X.sum(0) > 0], "incidence",
                   "Orsnes (1966) sub-periods 1a-3b (typological; partly circular)",
                   "Nielsen 1988; Baxter 1994", true_rank=tr)


def zuni_ware_dates() -> dict[str, tuple[int, int]]:
    """Ware date ranges parsed from the folio documentation (tree-ring dated types)."""
    rd = _member_bytes("folio", "man/zuni.Rd").decode("utf-8")
    return {code: (int(a), int(b)) for code, a, b in
            re.findall(r"\\item\{(\w+)\}\{.*?\((\d+)-(\d+)\)", rd)}


def zuni(min_sherds: int = 50) -> Dataset:
    d = read_rda("folio", "zuni").astype(float)
    d.index = [str(i) for i in d.index]
    d = d.loc[d.sum(1) >= min_sherds]
    dates = zuni_ware_dates()
    assert set(dates) == set(d.columns), "every ware needs a date range"
    mid = np.array([(dates[c][0] + dates[c][1]) / 2 for c in d.columns])
    mcd = (d.to_numpy() @ mid) / d.sum(1).to_numpy()                # mean ceramic date
    C = d.loc[:, d.sum(0) > 0]
    return Dataset("zuni", f"Zuni (Peeples & Schachner 2012), >= {min_sherds} sherds", "Zuni region, USA",
                   "CE 575-1400", C, "counts", "mean ceramic date from tree-ring-dated wares",
                   "Peeples & Schachner 2012, J. Archaeol. Sci. 39(8)", true_rank=mcd,
                   extra={"mcd": pd.Series(mcd, index=d.index)})


def munsingen() -> Dataset:
    d = (read_rda("folio", "munsingen").astype(float) > 0).astype(float)
    d.index = [str(i) for i in d.index]
    return Dataset("munsingen", "Munsingen-Rain (Hodson 1968)", "Bern, Switzerland", "La Tene",
                   _drop_empty(d), "incidence", "none", "Hodson 1968; Kendall 1971")


def mississippi() -> Dataset:
    d = read_rda("folio", "mississippi").astype(float)
    d.index = [str(i) for i in d.index]
    return Dataset("mississippi", "Mississippi (Lipo et al. 2015)", "Central Mississippi Valley, USA",
                   "late prehistoric", _drop_empty(d), "counts", "none", "Lipo et al. 2015, PLOS ONE 10(4)")


def tell_el_farah() -> Dataset:
    d = read_rda("archdata", "EIAGraves")
    C = d.drop(columns=["Type"]).T.astype(float)
    C.columns = [f"T{int(t)}" for t in d["Type"]]
    return Dataset("farah", "Tell el-Far'ah South (McClellan 1979)", "Southern Levant", "Early Iron Age",
                   _drop_empty(C), "counts", "none", "McClellan 1979, J. Field Archaeol. 6")


LOADERS = {"nelson": nelson, "merzbach": merzbach, "compiegne": compiegne, "boves": boves,
           "bornholm": bornholm, "zuni": zuni, "munsingen": munsingen, "mississippi": mississippi,
           "farah": tell_el_farah}
BENCHMARKS = ["compiegne", "merzbach", "boves", "nelson", "zuni", "bornholm"]
APPLICATIONS = ["farah", "mississippi", "munsingen"]


def load(key: str) -> Dataset:
    return LOADERS[key]()


def load_all(keys=None) -> dict[str, Dataset]:
    return {k: load(k) for k in (keys or list(LOADERS))}


def summary_table(datasets: dict[str, Dataset]) -> pd.DataFrame:
    return pd.DataFrame([dict(key=k, dataset=d.name, region=d.region, period=d.period, units=d.n,
                              types=d.counts.shape[1], kind=d.kind, items=int(d.counts.values.sum()),
                              ground_truth=d.truth) for k, d in datasets.items()])
