"""Independent finite stress audit of the small-link dichotomy."""
from itertools import combinations
from collections import Counter
from check_small_graphs import required


def matchings(edges):
    for k in range(len(edges)+1):
        for M in combinations(edges,k):
            if len({v for e in M for v in e})==2*k:
                yield M


def vertex_cover_with(edges,k):
    if not edges:
        return True
    if k<1:
        return False
    return any(vertex_cover_with([e for e in edges if v not in e],k-1)
               for v in edges[-1])


def classify(E):
    verts={v for e in E for v in e}
    deg=sorted(sum(v in e for e in E) for v in verts)
    if len(E)>=2 and max(deg)==len(E):
        return "star"
    if len(E)==3 and deg==[2,2,2]:
        return "triangle"
    if len(E)==4 and deg==[2,2,2,2]:
        return "four-cycle"
    if len(E)==4 and deg==[1,1,1,1,2,2]:
        centers=[v for v in verts if sum(v in e for e in E)==2]
        if tuple(sorted(centers)) not in E:
            return "two-two-edge-paths"
    return None


def main():
    # Four edges have at most eight incident vertices. Isolates do not matter.
    counts=Counter()
    for k in range(1,5):
        for E in combinations(combinations(range(8),2),k):
            strict=any(len(M)>0 and vertex_cover_with([e for e in E if e not in M],len(M)-1)
                       for M in matchings(E))
            category=classify(E)
            required(strict==(category is None),("small-link dichotomy",E,strict,category))
            counts[category or "strict"]+=1
    print("PASS small tight-link stress audit",dict(sorted(counts.items())))


if __name__=="__main__":
    main()
