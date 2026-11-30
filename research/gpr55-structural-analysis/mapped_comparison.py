"""Compare two structures using externally curated, one-to-one residue mappings.
Input CSV columns: generic_position,segment,mobile_x,mobile_y,mobile_z,reference_x,reference_y,reference_z.
Only include independently verified matched positions. This tool does not infer receptor identity or homology.
Dependencies: numpy; alignment.py in this directory.
"""
import argparse
import csv
import json
import numpy as np
from alignment import align, metrics

SEGMENTS = {f"TM{i}" for i in range(1,8)}

def compare(rows):
    seen = set()
    mobile, reference, segments = [], [], []
    for row in rows:
        key = row["generic_position"].strip()
        segment = row["segment"].strip()
        if not key or key in seen or segment not in SEGMENTS:
            raise ValueError(f"Missing, duplicate or invalid mapping: {key}")
        seen.add(key)
        segments.append(segment)
        mobile.append([float(row["mobile_"+axis]) for axis in "xyz"])
        reference.append([float(row["reference_"+axis]) for axis in "xyz"])
    x, y = np.asarray(mobile,float), np.asarray(reference,float)
    if not len(x) or not (np.isfinite(x).all() and np.isfinite(y).all()):
        raise ValueError("Missing or nonfinite coordinates")
    s = np.asarray(segments)
    output = {}
    for name, fit_segments in [("TM345",{"TM3","TM4","TM5"}),("all_helices",SEGMENTS)]:
        fit = np.isin(s,list(fit_segments))
        if not fit_segments.issubset(set(s)):
            output[name] = {"status":"insufficient_segment_coverage"}
            continue
        try:
            r,t = align(x[fit],y[fit])
        except ValueError as exc:
            output[name] = {"status":"invalid_fit","reason":str(exc)}
            continue
        output[name] = {"status":"computed","fit":metrics(x[fit],y[fit],r,t),
                        "segments":{k:metrics(x[s==k],y[s==k],r,t) for k in sorted(set(s))}}
    return output

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mapping_csv")
    args = parser.parse_args()
    with open(args.mapping_csv,newline="",encoding="utf-8-sig") as src:
        result = compare(csv.DictReader(src))
    print(json.dumps(result,indent=2,allow_nan=False))
    return int(any(v["status"]!="computed" for v in result.values()))

if __name__ == "__main__":
    raise SystemExit(main())
