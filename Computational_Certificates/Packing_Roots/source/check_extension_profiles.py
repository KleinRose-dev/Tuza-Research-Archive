"""Verify the graph geometry of the exceptional three-root port states."""

from itertools import combinations
import json
from pathlib import Path

from check_components import apex_types, edge, independent_cover, triangle


def components(triangles):
    groups = []
    while triangles:
        queue = [triangles.pop()]
        found = []
        while queue:
            current = queue.pop()
            found.append(current)
            linked = {t for t in triangles if len(t & current) == 2}
            triangles -= linked
            queue.extend(linked)
        groups.append(found)
    return groups


def audit(sample, port):
    roots = tuple(frozenset(t) for t in sample["roots"])
    original = set().union(*roots)
    assert len(original) == 7
    attached_root, = [t for t in roots if port in t]
    bases = sorted({e for t in roots for e in combinations(sorted(t), 2)})
    types = apex_types(7, bases)
    tips = [types[i][1] for i in sample["tip_type_indices"]]
    # Every type has all three bases from one old root, so no repetitions are
    # possible in the uncompressed graph having the three-root packing.
    assert all(frozenset(hood) in roots for hood in tips)
    assert len(tips) == len(set(tips))
    groups = components({frozenset(t) for t in sample["affected"]})
    support = [set().union(*group) for group in groups]
    for group, vertices in zip(groups, support):
        assert len(vertices) in (4, 5)
        assert set(group) == {frozenset(t) for t in combinations(sorted(vertices), 3)}
    active, = [block for block in support if attached_root <= block]
    assert len(active) == 4 and len(active - original) == 1
    assert active & original == attached_root
    profiles = sorted(map(len, support))
    assert profiles in ([4, 4, 4], [4, 5])
    for block in support:
        if block == active:
            continue
        assert len(block & attached_root) <= 1
        if len(block) == 5:
            assert block <= original
        else:
            assert len(block - original) == 1
    bought = {tuple(e) for e in sample["cover"]}
    assert len(bought) == 6
    assert all(bought.intersection(combinations(t, 2)) for t in sample["affected"])
    f = sum(triangle(t) for t in roots)
    assert sum(edge(a, b) for a, b in bases) == f
    return profiles


def audit_tight_three(certificate):
    roots = tuple(frozenset(t) for t in certificate["tight_three"][0]["roots"])
    n = len(set().union(*roots))
    bases = sorted({e for t in roots for e in combinations(sorted(t), 2)})
    types = apex_types(n, bases)
    for sample in certificate["tight_three"]:
        groups = components({frozenset(t) for t in sample["affected"]})
        supports = [set().union(*group) for group in groups]
        assert sorted(map(len, supports)) in ([4, 4, 4], [4, 5])
        for group, vertices in zip(groups, supports):
            assert set(group) == {frozenset(t) for t in combinations(sorted(vertices), 3)}
            assert sum(t <= vertices for t in roots) == len(vertices) - 3
        assert all(frozenset(types[i][1]) in roots for i in sample["tip_type_indices"])
        assert len(set(sample["tip_type_indices"])) == len(sample["tip_type_indices"])
        internal = tuple(triangle(t) for t in sample["affected"] if max(t) < n)
        exact = independent_cover(n, sample["core"], internal, sample["tip_type_indices"], types)
        assert exact is not None and exact.bit_count() == 6
        all_triangles = [triangle(t) for t in sample["triangles"]]
        assert all(any(a & b for a, b in combinations(pack, 2))
                   for pack in combinations(all_triangles, 4))
    return len(certificate["tight_three"])


if __name__ == "__main__":
    root = Path(__file__).resolve().parents[1] / "verification"
    certificate = json.loads((root / "path_symmetry_port.json").read_text())
    assert len(certificate["free_port_gap_six"]) == 3
    assert len(certificate["leaf_port_gap_six"]) == 14
    middle = [audit(example, 4) for example in certificate["free_port_gap_six"]]
    leaves = [audit(example, example["port"]) for example in certificate["leaf_port_gap_six"]]
    assert middle.count([4, 4, 4]) == 3
    assert leaves.count([4, 4, 4]) == 12 and leaves.count([4, 5]) == 2
    print("Extension profiles: 3 middle ports of type 4+4+4; "
          "12 leaf ports of type 4+4+4 and 2 of type 4+5.")
    hub = json.loads((root / "hub_symmetry.json").read_text())
    assert audit_tight_three(certificate) == 4
    assert audit_tight_three(hub) == 2
    print("All tight triples: four path-core states and two hub-core states; no cyclic state.")
