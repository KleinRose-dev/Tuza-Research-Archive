"""Rebuild the finite standard-branch enumeration and fixed graph examples."""
from itertools import combinations, product
import json
import platform
from pathlib import Path
from exact_packing import maximum_packing
from exact_cover import minimum_cover

ROOT = Path(__file__).resolve().parents[1] / "verification"
SHAPES = {
    "matching": ((0, 1), (2, 3), (4, 5)),
    "path-plus-edge": ((0, 1), (1, 2), (3, 4)),
    "path": ((0, 1), (1, 2), (2, 3)),
    "star": ((0, 1), (0, 2), (0, 3)),
}


def faces(edges):
    vertices = sorted({v for edge in edges for v in edge})
    return [frozenset(combinations(t, 2)) for t in combinations(vertices, 3)
            if set(combinations(t, 2)) <= edges]


def disjoint(families):
    return all(not (a & b) for a, b in combinations(families, 2))


def classify(ports):
    counts = dict(tips=0, valid_tips=0, masks=0, supported=0, retained=0,
                  cover3=0, star_pack3=0, two_triangles=0)
    n = max(v for e in ports for v in e) + 1
    for tips in product(range(n + 3), repeat=3):
        counts["tips"] += 1
        if any(t in e for t, e in zip(tips, ports)):
            continue
        groups = [{tuple(sorted((v, t))) for v in port} for port, t in zip(ports, tips)]
        old = set.union(*groups)
        if len(old) != 6 or old.intersection(ports):
            continue
        counts["valid_tips"] += 1
        optional = {tuple(sorted(set(a) ^ set(b))) for a, b in combinations(old, 2)
                    if len(set(a) & set(b)) == 1} - old - set(ports)
        for size in range(len(optional) + 1):
            for extra in combinations(sorted(optional), size):
                counts["masks"] += 1
                graph = old | set(extra)
                cross = [t for t in faces(graph) if sum(bool(t & g) for g in groups) >= 2]
                if set().union(*cross) != graph:
                    continue
                counts["supported"] += 1
                if not any(disjoint(pair) for pair in combinations(cross, 2)):
                    continue
                counts["retained"] += 1
                if any(all(set(c) & face for face in cross) for c in combinations(graph, 3)):
                    counts["cover3"] += 1
                    continue
                if ports != SHAPES["matching"] or len(set(tips)) != 1:
                    raise ValueError(("nonstar exception", ports, tips, extra))
                if any(disjoint(pack) for pack in combinations(cross, 3)):
                    counts["star_pack3"] += 1
                    continue
                leaf_faces = faces(set(extra))
                if len(extra) != 6 or len(leaf_faces) != 2 or len(
                    {v for tri in leaf_faces for edge in tri for v in edge}
                ) != 6:
                    raise ValueError(("unclassified state", ports, tips, extra))
                counts["two_triangles"] += 1
    return counts


def write(relative, data):
    (ROOT / relative).write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")


def graph_certificate(name, edges, groups=None, ports=None):
    groups = groups or []
    ports = ports or []
    all_faces = faces(edges)
    write(f"graphs/{name}/graph.json", {
        "vertices": sorted({v for e in edges for v in e}), "edges": sorted(edges),
        "groups": groups, "absent_ports": ports,
    })
    write(f"graphs/{name}/triangles.json", [sorted(t) for t in all_faces])
    write(f"packing-witnesses/{name}/maximum-packing.json",
          [sorted(t) for t in maximum_packing(all_faces)])
    write(f"covering-witnesses/{name}/minimum-cover.json", sorted(minimum_cover(all_faces)))
    rows = []
    for size in range(len(groups) + 1):
        for mask in combinations(range(len(groups)), size):
            removed = {e for i in mask for e in groups[i]}
            rest = faces(edges - removed)
            rows.append({"delete_groups": mask, "packing": len(maximum_packing(rest)),
                         "cover": len(minimum_cover(rest))})
    write(f"residual-tables/{name}/residual-parameters.json", rows)


def main():
    for relative in ("graphs/K5", "graphs/two_leaf_triangles",
                     "packing-witnesses/K5", "packing-witnesses/two_leaf_triangles",
                     "covering-witnesses/K5", "covering-witnesses/two_leaf_triangles",
                     "residual-tables/K5", "residual-tables/two_leaf_triangles",
                     "enumeration", "verification-results"):
        (ROOT / relative).mkdir(parents=True, exist_ok=True)
    write("enumeration/clique_residuals.json", {
        "python": platform.python_version(), "command": "python -B 03_Source_Code/generate_candidates.py",
        "counts": {name: classify(shape) for name, shape in SHAPES.items()},
    })
    graph_certificate("K5", set(combinations(range(5), 2)))
    leaves = ((0, 2, 5, 7), (1, 3, 4, 8))
    edges = {e for block in leaves for e in combinations(block, 2)}
    ports = list(SHAPES["matching"])
    groups = [[(v, 6) for v in port] for port in ports]
    graph_certificate("two_leaf_triangles", edges | {e for g in groups for e in g}, groups, ports)


if __name__ == "__main__":
    main()
