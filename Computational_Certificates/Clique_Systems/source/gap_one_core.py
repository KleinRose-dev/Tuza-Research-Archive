"""Finite audit of the four-K4 kernel in the tight gap-one theorem."""
from collections import Counter
from itertools import combinations, permutations
from pathlib import Path
import argparse
import json
from graph_exact import edge_index, packing, cover
from check_small_graphs import allowed_cover, allowed_pack, required

BASE=Path(__file__).resolve().parents[1]/"verification"
PERMS=[tuple(sum(1<<p[j] for j in range(4) if mask>>j&1)
             for mask in range(1,16)) for p in permutations(range(4))]
PAIRINGS=((0,1,2,3),(0,2,1,3),(0,3,1,2))


def canonical(counts):
    return min(tuple(counts[i] for i in p) for p in PERMS)


def encode(bags):
    counts=[0]*16
    for v in set.union(*(set(b) for b in bags)):
        counts[sum(1<<i for i,b in enumerate(bags) if v in b)]+=1
    return canonical(counts)


def decode(key):
    bags=[set() for _ in range(4)]
    v=0
    for slot,number in enumerate(key,1):
        for _ in range(number):
            for i,bag in enumerate(bags):
                if slot >> i & 1:
                    bag.add(v)
            v+=1
    return bags,v


def legal(bags):
    if len(set(map(frozenset,bags)))<4:
        return False
    adj={(i,j) for i,j in combinations(range(4),2) if len(bags[i] & bags[j])>=2}
    if not any((a,b) in adj and (c,d) in adj for a,b,c,d in PAIRINGS):
        return False
    seen={0}
    for _ in range(3):
        for i,j in adj:
            if i in seen or j in seen:
                seen.update((i,j))
    return len(seen)==4


def growth():
    def rec(bags,n):
        if len(bags)==4:
            if legal(bags):
                yield encode(bags)
            return
        for size in (2,3,4):
            for old in combinations(range(n),size):
                new=set(old)|set(range(n,n+4-size))
                if new not in bags and any(len(new & b)>=2 for b in bags):
                    yield from rec(bags+[new],n+4-size)
    return set(rec([set(range(4))],4))


def signatures():
    multi=sorted((i for i in range(1,16) if i.bit_count()>1),key=int.bit_count,reverse=True)
    def rec(j,remaining,counts):
        if j==len(multi):
            for i,k in enumerate(remaining):
                counts[1<<i]=k
            key=tuple(counts[1:])
            if key==canonical(counts) and legal(decode(key)[0]):
                yield key
            return
        slot=multi[j]
        idx=[i for i in range(4) if slot>>i&1]
        for count in range(min(remaining[i] for i in idx)+1):
            counts[slot]=count
            yield from rec(j+1,[a-count if i in idx else a
                                for i,a in enumerate(remaining)],counts)
        counts[slot]=0
    return set(rec(0,[4]*4,[0]*16))


def verify(independent):
    states=signatures() if independent else growth()
    results=[]
    totals=Counter()
    for key in sorted(states):
        bags,n=decode(key)
        edge_bit={e:1<<i for i,e in enumerate(edge_index(n))}
        def mask(points):
            return sum(edge_bit[e] for e in combinations(sorted(points),2))
        def faces(bag):
            return {mask(t) for t in combinations(sorted(bag),3)}
        core=set.union(*(set(combinations(sorted(b),2)) for b in bags))
        T=tuple(sorted(set.union(*(faces(b) for b in bags))))
        g=sum(edge_bit[e] for e in core)
        # The decision replay deliberately uses different branch ordering.
        def cv(family,k):
            return allowed_cover(family,k) if independent else len(cover(family))<=k
        totals["core_count"]+=1
        row={"signature":key,"vertices":n}
        if cv(T,5):
            totals["cover_with_five"]+=1
            row["result"]="cover-5"
        else:
            totals["remain"]+=1
            checked=0
            for quad in combinations(range(n),4):
                if set(quad) in bags:
                    continue
                missing=[e for e in combinations(quad,2) if e not in core]
                if len(missing)>2 or (len(missing)==2 and set(missing[0]) & set(missing[1])):
                    continue
                checked+=1
                required(cv(tuple(sorted(set(T)|faces(quad))),7),("surviving leaf",key,quad))
            row["candidate_leaves"]=checked
            totals["checked_candidate_leaves"]+=checked
            true_faces=tuple(sorted(mask(triangle) for triangle in combinations(range(n),3)
                                    if mask(triangle)&g==mask(triangle)))
            if T!=true_faces:
                totals["additional_triangles"]+=1
                row["result"]="additional-triangles"
            else:
                if independent:
                    k=0
                    while allowed_pack(T,k+1):
                        k+=1
                else:
                    k=len(packing(T))
                required(k!=3,("surviving four-bag core",key))
                row["result"]="rank-not-three"
                row["nu"]=k
                totals["rank_not_three"]+=1
        results.append(row)
    result={"counts":dict(totals),"profiles":results}
    path=BASE/"gap-one-core-primary.json"
    encoded=json.dumps(result,indent=2,sort_keys=True)+"\n"
    if independent:
        required(path.read_text(encoding="utf-8")==encoded,"independent kernel audit disagreement")
    else:
        path.write_text(encoded,encoding="utf-8")
    print("PASS four-K4 profiles",dict(totals))
    return result


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--independent",action="store_true")
    args=p.parse_args()
    verify(args.independent)
