"""Replay a concrete cone counterexample to tau + theta <= 3 nu + 1."""
import argparse
from itertools import combinations
import json
from pathlib import Path

BASE=Path(__file__).resolve().parents[1]/"verification"


def requirement(condition, message):
    if not condition:
        raise ValueError(message)


def clique_at_least(neighbors,mask,need):
    if not need:
        return ()
    if mask.bit_count()<need:
        return None
    # A proper greedy coloring of the candidate compatibility graph is a
    # rigorous clique upper bound, including for every processed prefix.
    order=[]
    bounds=[]
    left=mask
    colors=0
    while left:
        colors+=1
        avail=left
        while avail:
            bit=avail&-avail
            j=bit.bit_length()-1
            order.append(bit)
            bounds.append(colors)
            left^=bit
            avail &= left & ~neighbors[j]
    for bit,bound in zip(reversed(order),reversed(bounds)):
        if bound<need:
            return None
        j=bit.bit_length()-1
        tail=clique_at_least(neighbors,mask&neighbors[j],need-1)
        if tail is not None:
            return (j,)+tail
        mask^=bit
    return None


def generate(source,selection):
    # NetworkX is only used to discover an explicit matching witness.
    # Verification uses only the Python standard library.
    import networkx as nx
    original={tuple(sorted(int(z)-1 for z in row.split()[1:]))
              for row in Path(source).read_text(encoding="utf-8").splitlines() if row.startswith("e")}
    chosen=json.loads(Path(selection).read_text(encoding="utf-8"))["vertices"]
    n=len(chosen)
    edges={(i,j) for i,j in combinations(range(n),2)
           if tuple(sorted((chosen[i],chosen[j]))) not in original}
    graph=nx.Graph()
    graph.add_nodes_from(range(n))
    graph.add_edges_from(edges)
    matching=sorted(tuple(sorted(e)) for e in nx.max_weight_matching(graph,maxcardinality=True))
    neigh=[sum(1<<j for j in range(n) if j!=i and tuple(sorted((i,j))) not in edges)
           for i in range(n)]
    alpha=n//4+1
    while clique_at_least(neigh,(1<<n)-1,alpha+1) is not None:
        alpha+=1
    independent=None
    while independent is None:
        independent=clique_at_least(neigh,(1<<n)-1,alpha)
        if independent is None:
            alpha-=1
    result={"base_vertices":n,"base_edges":sorted(edges),"original_labels_zero_based":chosen,
            "matching":matching,"independent_set":independent,
            "cone_nu":len(matching),"cone_tau":n-alpha,"cone_theta":n-alpha}
    (BASE/"combined-inequality-cone.json").write_text(json.dumps(result,indent=2)+"\n",encoding="utf-8")


def verify():
    d=json.loads((BASE/"combined-inequality-cone.json").read_text(encoding="utf-8"))
    n=d["base_vertices"]
    edges={tuple(e) for e in d["base_edges"]}
    neigh=[{j for j in range(n) if tuple(sorted((i,j))) in edges}
           for i in range(n)]
    requirement(all(0<=i<j<n for i,j in edges) and all(not(neigh[i]&neigh[j]) for i,j in edges),
                "not a simple triangle-free base")
    seen={0}
    while True:
        larger=seen|set().union(*(neigh[i] for i in seen))
        if larger==seen:
            break
        seen=larger
    requirement(len(seen)==n,"disconnected base")
    matching=[tuple(e) for e in d["matching"]]
    requirement(set(matching)<=edges and len({a for e in matching for a in e})==2*len(matching)
                and len(matching)==n//2,"matching is not maximum by cardinality")
    I=d["independent_set"]
    alpha=len(I)
    requirement(set(I)<=set(range(n)) and len(set(I))==alpha and
                all(tuple(sorted(e)) not in edges for e in combinations(I,2)),
                "bad independent set")
    compatibles=[sum(1<<j for j in range(n) if j!=i and j not in neigh[i])
                 for i in range(n)]
    requirement(clique_at_least(compatibles,(1<<n)-1,alpha+1) is None,"independent set too short")
    # All cone triangles correspond to base edges. Packing = matching.
    # Replace any purchased base edge by one incident spoke to get a
    # vertex cover. All conflict cliques are stars because the base is triangle-free.
    nu,tau,theta=len(matching),n-alpha,n-alpha
    requirement((nu,tau,theta)==(d["cone_nu"],d["cone_tau"],d["cone_theta"]) and
                tau+theta>3*nu+1,"not a counterexample")
    print("PASS combined-inequality cone",n+1,(nu,tau,theta),f"{tau+theta}>{3*nu+1}")


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--generate",nargs=2,metavar=("ORIGINAL_DIMACS","SELECTION"))
    a=p.parse_args()
    if a.generate:
        generate(*a.generate)
    verify()
