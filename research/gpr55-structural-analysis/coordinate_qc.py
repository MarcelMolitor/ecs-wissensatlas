"""Inventory candidate structures. Python 3.10+; pip install biopython==1.85.
Run from this directory: python coordinate_qc.py
This is file/chain inventory, not validated receptor assignment or structural alignment.
"""
import csv
import hashlib
import math
from pathlib import Path
from urllib.request import urlopen
from Bio.PDB.MMCIF2Dict import MMCIF2Dict

ROOT = Path(__file__).resolve().parent
CACHE = ROOT / "coordinates"

def values(d, key, n, default="?"):
    v = d.get(key, [default] * n)
    if len(v) != n:
        raise ValueError(f"Inconsistent column {key}")
    return v

def inspect(path, pdb):
    d = MMCIF2Dict(str(path))
    if str(d.get("data_", "")).upper() != pdb:
        raise ValueError("Unexpected mmCIF block")
    atoms = d["_atom_site.label_atom_id"]
    n = len(atoms)
    cols = [values(d, "_atom_site."+k, n) for k in (
        "label_asym_id", "label_seq_id", "pdbx_PDB_model_num",
        "occupancy", "Cartn_x", "Cartn_y", "Cartn_z", "group_PDB")]
    chains = {}
    for atom, (chain, seq, model, occ, x, y, z, group) in zip(atoms, zip(*cols)):
        if atom != "CA" or model != "1" or seq in (".", "?") or group != "ATOM":
            continue
        if float(occ) <= 0 or not all(math.isfinite(float(v)) for v in (occ,x,y,z)):
            continue
        chains.setdefault(chain, set()).add(seq)
    if not chains:
        raise ValueError("No usable polymer C-alpha positions")
    return ";".join(f"{k}:{len(v)}" for k,v in sorted(chains.items()))

def main():
    CACHE.mkdir(exist_ok=True)
    fields = ["pdb_id","receptor","status","sha256","chain_ca_counts","error"]
    failed = False
    with (ROOT/"cross-receptor-candidates.csv").open(newline="", encoding="utf-8") as src, (ROOT/"coordinate-qc.csv").open("w", newline="", encoding="utf-8") as out:
        writer = csv.DictWriter(out, fieldnames=fields)
        writer.writeheader()
        for row in csv.DictReader(src):
            pdb = row["pdb_id"].upper()
            result = dict(pdb_id=pdb,receptor=row["receptor"],status="failed",sha256="",chain_ca_counts="",error="")
            try:
                if len(pdb)!=4 or not pdb.isalnum():
                    raise ValueError("Invalid PDB identifier")
                path = CACHE / (pdb+".cif")
                if not path.exists():
                    with urlopen(f"https://files.rcsb.org/download/{pdb}.cif", timeout=60) as response:
                        data = response.read()
                    tmp = path.with_suffix(".tmp")
                    tmp.write_bytes(data)
                    inspect(tmp,pdb)
                    tmp.replace(path)
                result["sha256"] = hashlib.sha256(path.read_bytes()).hexdigest()
                result["chain_ca_counts"] = inspect(path,pdb)
                result["status"] = "inventory_pass"
            except Exception as exc:
                result["error"] = str(exc)
                failed = True
            writer.writerow(result)
    return int(failed)

if __name__ == "__main__":
    raise SystemExit(main())
