"""Two independent growth orders for the private-face gap-two kernel."""
from collections import Counter
from functools import reduce
from itertools import combinations, permutations, product
from pathlib import Path
import argparse
import json
from graph_exact import edge_index, cover
from check_small_graphs import allowed_cover, required

BASE=Path(__file__).resolve().parents[1]/"verification"


def canonical(bags):
    h=len(bags)
    counts=[0]*(1<<h)
    for v in set.union(*(set(b) for b in bags)):
        counts[sum(1<<i for i,b in enumerate(bags) if v in b)]+=1
    bins={}
    for i in range(h):
        memberships=tuple(sum(counts[m] for m in range(1<<h)
                              if m.bit_count()==s and m>>i&1) for s in range(1,h+1))
        pair_counts=tuple(sorted(len(bags[i]&bags[j]) for j in range(h) if i!=j))
        bins.setdefault((memberships,pair_counts),[]).append(i)
    return min(tuple(counts[sum(1<<order[j] for j in range(h) if mask>>j&1)]
                     for mask in range(1,1<<h))
               for group in product(*(permutations(b) for _,b in sorted(bins.items())))
               for order in [sum((list(p) for p in group),[])])


def decode(key,h):
    bags=[set() for _ in range(h)]
    v=0
    for members,reps in enumerate(key,1):
        for _ in range(reps):
            for i,b in enumerate(bags):
                if members>>i&1:
                    b.add(v)
            v+=1
    return bags,v


def extend(bags,n,mate=None):
    for old_count in (2,3,4):
        for old in combinations(range(n),old_count):
            new=set(old)|set(range(n,n+4-old_count))
            shares=[len(new&b) for b in bags]
            if max(shares)!=2 or (mate is not None and shares[mate]!=2):
                continue
            yield [*bags,new],n+4-old_count


def perfect_matching(bags):
    if not bags:
        return True
    return any(len(bags[0]&b)==2 and perfect_matching(bags[1:i]+bags[i+1:])
               for i,b in enumerate(bags) if i)


def active_enough(bags):
    for i,D in enumerate(bags):
        active=set().union(*(set(combinations(sorted(D&E),2)) for j,E in enumerate(bags) if j!=i))
        inactive=set(combinations(sorted(D),2))-active
        if len(inactive)>2 or any(set(a)&set(b) for a,b in combinations(inactive,2)):
            return False
    return True


def use_budget(bags,n,independent):
    bits={e:1<<i for i,e in enumerate(edge_index(n))}
    faces=tuple(sorted({sum(bits[e] for e in combinations(t,2))
                        for b in bags for t in combinations(sorted(b),3)}))
    bound=2*len(bags)-4
    return allowed_cover(faces,bound) if independent else len(cover(faces))<=bound


def survivors(target,independent):
    keys={canonical([set(range(4)),{0,1,4,5}])}
    if independent:
        # The graph obtained by contracting the matched pairs is connected.
        for h in range(4,target+1,2):
            nxt=set()
            for key in keys:
                b,n=decode(key,h-2)
                for first,nn in extend(b,n):
                    for both,last in extend(first,nn,len(first)-1):
                        if h==target and any(sum(len(D&E)==2 for E in both if E!=D)<3 for D in both):
                            continue
                        nxt.add(canonical(both))
            keys={key for key in nxt if not use_budget(*decode(key,h),True)}
    else:
        for h in range(3,target+1):
            nxt=set()
            for key in keys:
                b,n=decode(key,h-1)
                for nxt_b,_ in extend(b,n):
                    if h==target and (not perfect_matching(nxt_b) or
                       any(sum(len(D&E)==2 for E in nxt_b if E!=D)<3 for D in nxt_b)):
                        continue
                    nxt.add(canonical(nxt_b))
            keys={key for key in nxt if h<4 or not use_budget(*decode(key,h),False)}
    return keys


def run(independent):
    profiles=[]
    totals={}
    for h in (4,6):
        keys=survivors(h,independent)
        count=Counter()
        for key in sorted(keys):
            b,n=decode(key,h)
            count["cores_surviving_budget"]+=1
            trial=[None] if h==6 else []
            for points in combinations(range(n),4):
                D=set(points)
                if any(len(D&E)>2 for E in b):
                    continue
                missing=[e for e in combinations(points,2)
                         if not any(set(e)<=E for E in b)]
                if len(missing)>2 or any(set(a)&set(c) for a,c in combinations(missing,2)):
                    continue
                trial.append(D)
            for D in trial:
                full=b+([D] if D is not None else [])
                count["extensions_checked"]+=1
                required(not active_enough(full),("gap-two extension survived",key,h,D))
            profiles.append({"core_size":h,"key":key,"vertices":n,"extensions":len(trial)})
        totals[str(h)]=dict(count)
    data={"counts":totals,"profiles":profiles}
    encoded=json.dumps(data,indent=2,sort_keys=True)+"\n"
    path=BASE/"gap-two-core-primary.json"
    if independent:
        required(path.read_text(encoding="utf-8")==encoded,"gap-two recurrence mismatch")
    else:
        path.write_text(encoded,encoding="utf-8")
    print("PASS private-face gap-two kernels",totals)
    return data


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--independent",action="store_true")
    args=p.parse_args()
    run(args.independent)
