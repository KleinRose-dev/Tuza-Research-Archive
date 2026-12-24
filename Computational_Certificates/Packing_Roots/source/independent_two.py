"""Independent, non-prefix enumeration and tip-cover evaluation for q=2."""

from collections import Counter
from hashlib import sha256
from itertools import combinations, combinations_with_replacement
import json
from pathlib import Path

from check_components import edge, independent_cover, root_k4, triangle


def has_three(triangles):
    for a, b, c in combinations(triangles, 3):
        if not ((a & b) or (a & c) or (b & c)):
            return True
    return False


def main():
    roots = ((0, 1, 2), (0, 3, 4))
    n = 5
    root_masks = tuple(triangle(t) for t in roots)
    f = sum(root_masks)
    f_edges = sorted({e for t in roots for e in combinations(t, 2)})
    endpoint_sets = set()
    for size in range(2, n + 1):
        for neighbourhood in combinations(range(n), size):
            trace = tuple(e for e in f_edges if set(e) <= set(neighbourhood))
            if set(neighbourhood) == {p for e in trace for p in e}:
                endpoint_sets.add((trace, neighbourhood))
    types = [(trace, hood, max(sum(x in e for e in trace) for x in hood))
             for trace, hood in sorted(endpoint_sets)]
    optional = [(a, b) for a, b in combinations(range(n), 2) if (a, b) not in f_edges]
    counts = Counter()
    keys = []
    for num_extra in range(len(optional) + 1):
        for extra in combinations(optional, num_extra):
            edges = set(f_edges) | set(extra)
            core = sum(edge(*e) for e in edges)
            core_triangles = tuple(triangle(t) for t in combinations(range(n), 3)
                                   if set(combinations(t, 2)) <= edges)
            internal = tuple(t for t in core_triangles if t & f)
            for tip_count in range(5):
                for tips in combinations_with_replacement(range(len(types)), tip_count):
                    if any(m > types[i][2] for i, m in Counter(tips).items()):
                        continue
                    all_triangles = list(core_triangles)
                    support = core
                    for tip, typ in enumerate(tips, n):
                        hood = types[typ][1]
                        support |= sum(edge(a, tip) for a in hood)
                        all_triangles.extend(triangle((a, b, tip))
                                             for a, b in combinations(hood, 2) if (a, b) in edges)
                    if has_three(all_triangles):
                        continue
                    keys.append((core, tips))
                    purchase = independent_cover(n, core, internal, tips, types)
                    assert purchase is not None and purchase.bit_count() <= 4
                    counts[f"lambda_{purchase.bit_count()}"] += 1
                    counts["eligible"] += 1
                    for i, root in enumerate(roots):
                        if root_k4(root, n + tip_count, support):
                            continue
                        for e in combinations(root, 2):
                            choice = independent_cover(
                                n, core, internal, tips, types, edge(*e), (root_masks[i],)
                            )
                            assert choice is not None and choice.bit_count() <= 4
                            counts["ordinary_boundary_queries"] += 1
    reference = json.loads(
        (Path(__file__).resolve().parents[1] / "verification" / "two.json").read_text()
    )
    fingerprint = sha256(
        "".join(f"{core}:{tips}\n" for core, tips in sorted(keys)).encode()
    ).hexdigest()
    assert fingerprint == reference["accepted_key_sha256"]
    assert all(reference["counts"][k] == v for k, v in counts.items())
    print("Independent q=2:", dict(counts), fingerprint)


if __name__ == "__main__":
    main()
