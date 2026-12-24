"""Complete generation and direct verification of padded three-edge link cases."""
from itertools import combinations
from pathlib import Path
import argparse
import json

BASE=Path(__file__).resolve().parents[1] / "verification"
FILE=BASE/"wke-three-extra-edges.jsonl"


def need(test,msg):
    if not test:
        raise ValueError(msg)


def pad(endpoints,blocks):
    top=endpoints
    edges=[]
    for block in sorted(blocks):
        vertices=list(block)+list(range(top,top+3-len(block)))
        top+=3-len(block)
        edges.extend(combinations(vertices,2))
    return top,tuple(sorted(edges))


def rgs(endpoints):
    def visit(seq,lim):
        if len(seq)==endpoints:
            yield tuple(tuple(i for i,x in enumerate(seq) if x==k) for k in range(1,lim+1))
        else:
            for x in range(lim+2):
                if x==0 or seq.count(x)<3:
                    yield from visit(seq+(x,),max(lim,x))
    yield from visit((),0)


def enumerate_states(blocks,independent=False):
    states=set()
    for m in range(1,4):
        for n in range(2,2*m+1):
            parts=[pad(n,p) for p in blocks(n)]
            universe=list(combinations(range(n),2))
            for extra in combinations(universe,m):
                if {v for e in extra for v in e} != set(range(n)):
                    continue
                for size,base in parts:
                    if not set(extra).intersection(base):
                        states.add((m,size,base,extra))
    return states


def check_cover(edges,budget):
    if not edges:
        return ()
    if budget<=0:
        return None
    for u in edges[0]:
        solution=check_cover(tuple(e for e in edges if u not in e),budget-1)
        if solution is not None:
            return (u,)+solution
    return None


def find_witness(size,base,extra):
    edges=tuple(sorted(base+extra))
    def rec(i,free,picked):
        cover=check_cover(tuple(e for e in edges if e not in picked),len(picked))
        if cover is not None:
            return picked,cover
        for j in range(i,len(edges)):
            u,v=edges[j]
            if u in free and v in free:
                hit=rec(j+1,free-{u,v},picked+(edges[j],))
                if hit is not None:
                    return hit
        return None
    return rec(0,set(range(size)),())


def independent_blocks(n):
    def partitions(remaining):
        if not remaining:
            yield ()
            return
        first,*rest=remaining
        for size in range(min(2,len(rest))+1):
            for chosen in combinations(rest,size):
                for tail in partitions([x for x in rest if x not in chosen]):
                    yield ((first,*chosen),)+tail

    # Pick exactly the marked endpoints falling in original triangles.
    for size in range(n+1):
        for inside in combinations(range(n),size):
            yield from partitions(inside)


def verify():
    wanted=enumerate_states(independent_blocks)
    result={1:0,2:0,3:0}
    with FILE.open(encoding="utf-8") as f:
        for line in f:
            obj=json.loads(line)
            n=obj["vertices"]
            base=tuple(map(tuple,obj["base"]))
            extra=tuple(map(tuple,obj["extra"]))
            key=(len(extra),n,base,extra)
            need(key in wanted,("duplicate or unexpected state",key))
            wanted.remove(key)
            edges=set(base+extra)
            match=list(map(tuple,obj["matching"]))
            cover=obj["cover"]
            need(set(match)<=edges and len({x for e in match for x in e})==2*len(match),
                 ("bad matching",key))
            need(len(set(cover))==len(cover) and len(cover)<=len(match)
                 and all(type(u) is int and 0<=u<n for u in cover)
                 and all(set(cover).intersection(e) for e in edges-set(match)),
                 ("bad vertex cover",key))
            result[len(extra)]+=1
    need(not wanted,("omitted states",len(wanted)))
    need(result=={1:4,2:132,3:11396},("wrong state counts",result))
    print("PASS padded link witness replay",result)
    return result


def generate():
    states=sorted(enumerate_states(rgs))
    with FILE.open("w",encoding="utf-8",newline="\n") as f:
        for _,size,base,extra in states:
            witness=find_witness(size,base,extra)
            need(witness is not None,("WKE counterexample",size,base,extra))
            matching,cover=witness
            data={"vertices":size,"base":base,"extra":extra,"matching":matching,"cover":cover}
            f.write(json.dumps(data,separators=(",",":"))+"\n")


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--generate",action="store_true")
    args=p.parse_args()
    if args.generate:
        generate()
    verify()
