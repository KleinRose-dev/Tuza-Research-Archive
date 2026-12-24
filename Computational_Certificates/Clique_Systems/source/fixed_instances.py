"""Exact witnesses for the sharp threshold and separation examples."""
from itertools import combinations,product
from pathlib import Path
import argparse
import json
from graph_exact import edge_index,face_masks,packing,cover,clique_partition
from check_small_graphs import reconstruct,exact_decisions,required

BASE=Path(__file__).resolve().parents[1]/"verification"


def clique(v):
    return set(combinations(sorted(v),2))


def wheel_chain():
    vertices=list(range(6))
    edges=set()
    bound=6
    for i in range(3):
        a,b,c,d,e,z=vertices
        edges.update(tuple(sorted(edge)) for edge in ((a,b),(b,c),(c,d),(d,e),(e,a),
                     (a,z),(b,z),(c,z),(d,z),(e,z)))
        vertices=[c,d,bound,bound+1,bound+2,bound+3]
        if i<2:
            bound+=4
    return bound,edges


def torus():
    def v(x,y):
        return (x%4)*4+y%4
    graph=set()
    faces=[]
    covers=set()
    for x,y in product(range(4),repeat=2):
        a,b,c,d=v(x,y),v(x+1,y),v(x+1,y+1),v(x,y+1)
        face=clique((a,b,c))
        graph.update(face|clique((a,d,c)))
        faces.append(face)
        covers.add(tuple(sorted((a,c))))
    return graph,faces,covers


def ordinary_cases():
    n,e=wheel_chain()
    return {
        "K5":(5,clique(range(5)),{(0,1)},(2,4,3),(2,3,2)),
        "three-wheels":(n,e,set(),(6,8,8),(6,8,8)),
    }


def generate():
    result={}
    for name,(n,E,F,old,new) in ordinary_cases().items():
        index={e:1<<i for i,e in enumerate(edge_index(n))}
        def witnesses(edges):
            faces=face_masks(n,sum(index[e] for e in edges))
            return {"packing":packing(faces),"cover":cover(faces),"partition":clique_partition(faces)}
        result[name]={"n":n,"edges":sorted(E),"deleted":sorted(F),"original":witnesses(E),
                      "residual":witnesses(E-F)}
    graph,p,c=torus()
    spine=(0,5)
    result["torus"]={"n":16,"edges":sorted(graph),"original":{"packing":[sorted(t) for t in p],
                    "cover":sorted(c)},"deleted":[spine],"residual":{"packing":[sorted(t) for t in p
                     if spine not in t],"cover":sorted(c-{spine})}}
    (BASE/"fixed-instances.json").write_text(json.dumps(result,indent=2)+"\n",encoding="utf-8")


def verify():
    data=json.loads((BASE/"fixed-instances.json").read_text(encoding="utf-8"))
    required(set(data)==set(ordinary_cases())|{"torus"},"fixed inventory")
    for name,(n,E,F,old,new) in ordinary_cases().items():
        obj=data[name]
        required(n==obj["n"] and E==set(map(tuple,obj["edges"])) and F==set(map(tuple,obj["deleted"])),
                 "graph mismatch")
        index={e:1<<i for i,e in enumerate(edge_index(n))}
        for state,edges,expect in [("original",E,old),("residual",E-F,new)]:
            ts=reconstruct(n,sum(index[e] for e in edges))
            actual=exact_decisions(ts)
            required(actual==expect,(name,state,actual,expect))
            wit=obj[state]
            P,C,Q=wit["packing"],wit["cover"],wit["partition"]
            required((len(P),len(C),len(Q))==actual,"objective witness length")
            required(all(t in ts for t in P) and all(not(a&b) for a,b in combinations(P,2)),
                     "packing witness")
            required(set(C)<={index[e] for e in edges} and all(any(e&t for e in C) for t in ts),
                     "cover witness")
            required(sorted(t for q in Q for t in q)==list(ts) and
                     all(all(a&b for a,b in combinations(q,2)) for q in Q),"partition witness")
            print("PASS",name,state,actual)
    state=data["torus"]
    n=state["n"]
    E=set(map(tuple,state["edges"]))
    F=set(map(tuple,state["deleted"]))
    required(n==16 and E==torus()[0] and F=={(0,5)},"torus encoding")
    index={e:1<<i for i,e in enumerate(edge_index(n))}
    for label,graph,wanted in (("original",E,16),("residual",E-F,15)):
        triangles=reconstruct(n,sum(index[e] for e in graph))
        P=[sum(index[e] for e in map(tuple,t)) for t in state[label]["packing"]]
        C=set(map(tuple,state[label]["cover"]))
        required(len(P)==len(C)==wanted and set(P)<=set(triangles) and
                 all(not (a&b) for a,b in combinations(P,2)),"torus pack")
        required(C<=graph and all(any(index[e]&t for e in C) for t in triangles),"torus cover")
        print("PASS torus",label,(wanted,wanted),"by equality of feasible witness sizes")


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--generate",action="store_true")
    args=p.parse_args()
    if args.generate:
        generate()
    verify()
