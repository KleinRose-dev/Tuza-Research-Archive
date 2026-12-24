"""Independent enumeration using adjacency, edge bitsets and decision recursion."""
from itertools import combinations, product
import json
from pathlib import Path

PORTS = {
    "matching": [(0, 1), (2, 3), (4, 5)],
    "path-plus-edge": [(0, 1), (1, 2), (3, 4)],
    "path": [(0, 1), (1, 2), (2, 3)],
    "star": [(0, 1), (0, 2), (0, 3)],
}


def packing(masks, demand):
    if demand == 0:
        return True
    return any(packing([b for b in masks[i+1:] if not a & b], demand-1)
               for i, a in enumerate(masks) if len(masks)-i >= demand)


def cover(masks, budget):
    if not masks:
        return True
    if not budget:
        return False
    pivot = masks[0]
    while pivot:
        bit = pivot & -pivot
        if cover([m for m in masks if not m & bit], budget-1):
            return True
        pivot ^= bit
    return False


def verify(path):
    expected = json.loads(Path(path).read_text(encoding="utf-8"))["counts"]
    for name, ports in PORTS.items():
        count = dict.fromkeys(("tips", "valid_tips", "masks", "supported", "retained",
                               "cover3", "star_pack3", "two_triangles"), 0)
        n = max(max(e) for e in ports) + 4
        for tips in product(range(n), repeat=3):
            count["tips"] += 1
            labels = {}
            for group, ((a, b), t) in enumerate(zip(ports, tips)):
                if t not in (a, b):
                    labels[tuple(sorted((a, t)))] = group
                    labels[tuple(sorted((b, t)))] = group
            if len(labels) != 6 or any(port in labels for port in ports):
                continue
            count["valid_tips"] += 1
            records = []
            optional = set()
            for a, b, c in combinations(range(n), 3):
                tri = ((a, b), (a, c), (b, c))
                if len({labels[e] for e in tri if e in labels}) < 2:
                    continue
                missing = [e for e in tri if e not in labels]
                if any(e in ports for e in missing):
                    continue
                optional.update(missing)
                records.append((tri, missing))
            optional = sorted(optional)
            ids = {e: 1 << i for i, e in enumerate([*labels, *optional])}
            prepared = [(sum(ids[e] for e in tri), sum(ids[e] for e in missing))
                        for tri, missing in records]
            for subset in range(1 << len(optional)):
                count["masks"] += 1
                chosen = subset << 6
                masks = [tri for tri, missing in prepared if missing & chosen == missing]
                support = 0
                for tri in masks:
                    support |= tri
                if support != (chosen | 63):
                    continue
                count["supported"] += 1
                if not packing(masks, 2):
                    continue
                count["retained"] += 1
                if cover(masks, 3):
                    count["cover3"] += 1
                    continue
                if name != "matching" or len(set(tips)) != 1:
                    raise ValueError("unexpected geometry")
                if packing(masks, 3):
                    count["star_pack3"] += 1
                    continue
                # A graph on six leaves with exactly one two-regular
                # component per three vertices is two disjoint triangles.
                leaf_edges = {e for e in optional if ids[e] & chosen}
                adj = {v: {w for w in range(6) if tuple(sorted((v, w))) in leaf_edges}
                       for v in range(6)}
                if len(leaf_edges) != 6 or any(len(adj[v]) != 2 or
                    tuple(sorted(adj[v])) not in leaf_edges for v in range(6)):
                    raise ValueError("unexpected leaf graph")
                count["two_triangles"] += 1
        if count != expected[name]:
            raise ValueError((name, count, expected[name]))
        print("PASS standard branch", name, count)


if __name__ == "__main__":
    verify(Path(__file__).resolve().parents[1] /
           "verification/enumeration/clique_residuals.json")
