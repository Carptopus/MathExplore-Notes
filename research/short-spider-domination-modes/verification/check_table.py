"""Check coverage and every directed comparison in a frozen endpoint table.

This does not regenerate the Newton sign certificates. No dependencies.
"""
import json
from pathlib import Path
import sys


def need(condition, message):
    if not condition:
        raise ValueError(message)


def retained(a, c):
    # 14400*(8+abs(1-a/2-c/6))*2**(-a)*(5/6)**c >= 1.
    return 2400*(48+abs(6-3*a-c))*5**c >= 2**a*6**c


def check(filename):
    data = json.loads(Path(filename).read_text(encoding="utf-8"))
    endpoints = {}
    for a, c, residue, t0, low, high in data["endpoint_rows"]:
        key = (a, c, residue)
        need(key not in endpoints and low <= high, f"invalid interval: {key}")
        need(400 <= a+c+3*t0+residue <= 402, f"wrong threshold: {key}")
        endpoints[key] = (t0, low, high)
    used, edges, origins, carry_counts = set(), 0, set(), [0, 0, 0]
    for a in range(100):
        for c in range(100-a):
            for A,C,db in ((a+1,c,0),(a-1,c,1),(a,c+1,-1)):
                if A < 0 or not (retained(a,c) or retained(A,C)):
                    continue
                edges += 1
                origins.add((a,c))
                for r in range(3):
                    t,l,h = endpoints[a,c,r]
                    b = 3*t+r
                    u,R = divmod(b+db,3)
                    start,L,H = endpoints[A,C,R]
                    used.update(((a,c,r),(A,C,R)))
                    need(u>=start, "endpoint not covered at threshold")
                    need(2*u+L>=2*t+h and 2*u+H<=2*t+l+1,
                         f"directed comparison failed: {(a,c,r,A,C)}")
                    carry_counts[u-t+1]+=1
    need(used==set(endpoints) and len(used)==2169, "endpoint mismatch")
    need(len(origins)==data["old_profiles"]==722 and edges==data["edge_types"]==1959,
         "profile/edge mismatch")
    need(carry_counts==[653,4571,653] and sum(carry_counts)==data["comparisons"]==5877
         and data["unresolved"]==[], "comparison counts or unresolved list")
    print("PASS: 2169 endpoint rows; 5877 comparisons; carries -1/0/+1: 653/4571/653.")


if __name__=="__main__":
    check(sys.argv[1])
