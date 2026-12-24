"""Complete exact six-label sweep, with separate decision replay."""
from collections import Counter
from functools import lru_cache
from itertools import combinations
from pathlib import Path
import argparse
import json
import time
from graph_exact import edge_index, face_masks, packing, cover, clique_partition

BASE = Path(__file__).resolve().parents[1] / "verification"


def required(condition, description):
    if not condition:
        raise ValueError(description)


def reconstruct(n, emask):
    ids = {edge: 1 << i for i,edge in enumerate(edge_index(n))}
    neigh = [set() for _ in range(n)]
    for a,b in ids:
        if emask & ids[a,b]:
            neigh[a].add(b)
            neigh[b].add(a)
    return tuple(sorted(ids[a,b] | ids[a,c] | ids[b,c]
                        for a,b in ids if b in neigh[a]
                        for c in neigh[a] & neigh[b] if c > b))


@lru_cache(maxsize=100000)
def allowed_pack(faces,k):
    if not k:
        return True
    return any(allowed_pack(tuple(t for t in faces[i+1:] if not t & f),k-1)
               for i,f in enumerate(faces) if len(faces)-i >= k)


@lru_cache(maxsize=100000)
def allowed_cover(faces,k):
    if not faces:
        return True
    if not k:
        return False
    f = faces[-1]
    while f:
        bit = f & -f
        f ^= bit
        if allowed_cover(tuple(t for t in faces if not t & bit),k-1):
            return True
    return False


@lru_cache(maxsize=100000)
def allowed_partition(faces,k):
    # Complement coloring, with DSATUR selection and one fresh color per step.
    if not faces:
        return True
    if not k:
        return False
    m=len(faces)
    incompatible=[{j for j,t in enumerate(faces) if not(t & s)} for s in faces]
    colors=[-1]*m

    def color(remaining,used):
        if not remaining:
            return True
        def blocked(v):
            return {colors[w] for w in incompatible[v] if colors[w] >= 0}
        v=max(remaining,key=lambda i:(len(blocked(i)),len(incompatible[i]),i))
        forbidden=blocked(v)
        for candidate in range(min(k,used+1)):
            if candidate in forbidden:
                continue
            colors[v]=candidate
            if color(remaining-{v},max(used,candidate+1)):
                return True
            colors[v]=-1
        return False

    return color(set(range(m)),0)


def exact_decisions(faces):
    nu=0
    while allowed_pack(faces,nu+1):
        nu+=1
    tau=nu
    while not allowed_cover(faces,tau):
        tau+=1
    theta=nu
    while not allowed_partition(faces,theta):
        theta+=1
    return nu,tau,theta


def exact_generator(faces):
    return len(packing(faces)),len(cover(faces)),len(clique_partition(faces))


def next_numeric(faces,k,tau,n_edges,cap):
    active=0
    for f in faces:
        active|=f
    resources=[1 << i for i in range(n_edges) if active >> i & 1]
    for count in range(1,cap+1):
        for group in combinations(resources,count):
            mask=sum(group)
            rest=tuple(t for t in faces if not t & mask)
            if allowed_pack(rest,k):
                continue
            loss=1
            while allowed_pack(rest,k-loss) is False:
                loss+=1
            if tau-2*loss <= 0 or not allowed_cover(rest,tau-2*loss-1):
                return mask,loss
    return None


def sweep(independent):
    n=6
    ne=len(edge_index(n))
    data=[None]*(1<<ne)
    counts=Counter()
    first={}
    for graph in range(1<<ne):
        faces=reconstruct(n,graph) if independent else face_masks(n,graph)
        params=exact_decisions(faces) if independent else exact_generator(faces)
        data[graph]=params
        k,tau,theta=params
        counts["graphs"]+=1
        counts["nonempty_triangles"]+=bool(k)
        counts["gap_"+str(theta-k)]+=1
        required(tau<=2*k,("strict counterexample in six labels",graph,params))
        if k and theta-k<=1:
            counts["gap_at_most_one_with_triangles"]+=1
            if independent:
                hit=next_numeric(faces,k,tau,ne,2 if theta==k else 6)
                required(hit is not None,("compensation lemma",graph,params))
                counts["compensation_verified"]+=1
                size=hit[0].bit_count()
                counts["smallest_numeric_size_"+str(size)]+=1
                first.setdefault(str(size),{"mask":graph,"deletion":hit[0],"rank_loss":hit[1]})
    for graph, (k,tau,theta) in enumerate(data):
        if k:
            faces=reconstruct(n,graph) if independent else face_masks(n,graph)
            for bit in (1 << i for i in range(ne) if graph >> i & 1):
                kp,cp,tp=data[graph ^ bit]
                if tp==kp and sum(bool(t & bit) for t in faces)>=4:
                    counts["four_page_gap_zero_deletions"]+=1
                    required(tau<=2*k-1,("unconditional four-page theorem",graph,bit))
        if not k or tau!=2*k:
            continue
        counts["positive_tight"]+=1
        faces=reconstruct(n,graph) if independent else face_masks(n,graph)
        for bit in (1 << i for i in range(ne) if graph >> i & 1):
            codegree=sum(bool(t & bit) for t in faces)
            kp,cp,tp=data[graph ^ bit]
            required(kp==k,("tight deletion rank",graph,bit))
            if codegree>=4:
                counts["tight_spines_at_least_four"]+=1
                required(tp>kp,("four-page theorem",graph,bit))
            if codegree==3 and tp==kp:
                counts["tight_three_page_gap_zero"]+=1
                first.setdefault("three_page",{"mask":graph,"spine":bit})
    common={name:value for name,value in counts.items()
            if name!="compensation_verified" and not name.startswith("smallest_numeric_size_")}
    return {"common":common, "details":{name:value for name,value in counts.items() if name not in common},
            "first":first}


def main():
    p=argparse.ArgumentParser()
    p.add_argument("--independent",action="store_true")
    p.add_argument("--verify-archive",action="store_true")
    args=p.parse_args()
    result=sweep(args.independent)
    if args.independent:
        reference=json.loads((BASE/"six-label-primary.json").read_text(encoding="utf-8"))
        required(reference["common"]==result["common"],"independent six-label counts disagree")
    dst=BASE/("six-label-independent.json" if args.independent else "six-label-primary.json")
    payload=json.dumps(result,indent=2,sort_keys=True)+"\n"
    if args.verify_archive:
        required(dst.read_text(encoding="utf-8")==payload,"fixed sweep archive does not match replay")
    else:
        dst.write_text(payload,encoding="utf-8")
    print(json.dumps(result,sort_keys=True))


if __name__=="__main__":
    main()
