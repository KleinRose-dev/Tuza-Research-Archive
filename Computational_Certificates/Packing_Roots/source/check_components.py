"""Enumerate exact finite supports of connected two- or three-root components."""

import argparse
from collections import Counter
from functools import lru_cache
from hashlib import sha256
from itertools import combinations, permutations
import json
from pathlib import Path


SHAPES = {
    "two": ((0, 1, 2), (0, 3, 4)),
    "path": ((0, 1, 2), (0, 3, 4), (3, 5, 6)),
    "hub": ((0, 1, 2), (0, 3, 4), (0, 5, 6)),
    "cycle": ((0, 1, 3), (1, 2, 4), (0, 2, 5)),
}


def edge(a, b):
    a, b = sorted((a, b))
    return 1 << (b * (b - 1) // 2 + a)


def triangle(t):
    return sum(edge(a, b) for a, b in combinations(t, 2))


def bits(mask):
    while mask:
        low = mask & -mask
        yield low
        mask ^= low


@lru_cache(maxsize=16000)
def pack(family, size):
    """Return a witness of the requested size, or None."""
    if not size:
        return ()
    if len(family) < size:
        return None
    for i, t in enumerate(family[:len(family) - size + 1]):
        tail = tuple(u for u in family[i + 1:] if not t & u)
        subpack = pack(tail, size - 1)
        if subpack is not None:
            return (t, *subpack)
    return None


@lru_cache(maxsize=32000)
def cover(family, budget):
    """Return a feasible edge mask, or None. Branch on one uncovered triangle."""
    if not family:
        return 0
    if budget <= 0:
        return None
    pivot = family[0]
    ordered = sorted(bits(pivot), key=lambda e: -sum(bool(e & t) for t in family))
    for e in ordered:
        subcover = cover(tuple(t for t in family if not t & e), budget - 1)
        if subcover is not None:
            return subcover | e
    return None


def root_k4(root, vertices, support):
    return any(
        all(support & edge(a, b) for a, b in combinations((*root, x), 2))
        for x in range(vertices) if x not in root
    )


def apex_types(n, bases):
    trace_to_points = {}
    for mask in range(1 << n):
        trace = tuple((a, b) for a, b in bases if mask >> a & 1 and mask >> b & 1)
        if not trace:
            continue
        points = tuple(sorted({v for pair in trace for v in pair}))
        trace_to_points[trace] = points
    # Buying every remaining base costs at most maximum degree times
    # the vertex-cover cost at one apex.
    return [
        (trace, points, max(sum(v in e for e in trace) for v in points))
        for trace, points in sorted(trace_to_points.items())
    ]


def support_mask(n, core, tips, types):
    return core | sum(
        edge(a, x)
        for x, typ in enumerate(tips, n)
        for a in types[typ][1]
    )


def all_triangle_masks(n, support):
    return [
        (t, triangle(t))
        for t in combinations(range(n), 3) if triangle(t) & support == triangle(t)
    ]


def export_example(roots, n, core, tips, types, bought, proof):
    order = n + len(tips)
    support = support_mask(n, core, tips, types)
    triangles = all_triangle_masks(order, support)
    f = sum(triangle(t) for t in roots)
    affected = [(t, m) for t, m in triangles if m & f]
    if bought is not None:
        assert all(bought & m for _, m in affected)
    return {
        "roots": roots,
        "adjacency": [sorted(b for b in range(order) if a != b and support & edge(a, b))
                      for a in range(order)],
        "triangles": [t for t, _ in triangles],
        "affected": [t for t, _ in affected],
        "cover": None if bought is None else [
            e for e in combinations(range(order), 2) if bought & edge(*e)
        ],
        "proof": proof,
    }


def independent_cover(n, core, internal, tips, types, required=0, doubled=()):
    """Enumerate all internal selections and exact tip vertex covers."""
    cost = float("inf")
    answer = None
    inner_edges = list(bits(core))
    for mask in range(1 << len(inner_edges)):
        inside = sum(e for i, e in enumerate(inner_edges) if mask >> i & 1)
        if inside & required != required or any((inside & t).bit_count() < 2 for t in doubled):
            continue
        if inside.bit_count() >= cost or any(not inside & t for t in internal):
            continue
        bought = inside
        for x, typ in enumerate(tips, n):
            bases, points, _ = types[typ]
            unhit = tuple({a, b} for a, b in bases if not inside & edge(a, b))
            spoke_cover = next(
                selected
                for size in range(len(points) + 1)
                for selected in combinations(points, size)
                if all(e.intersection(selected) for e in unhit)
            )
            bought |= sum(edge(a, x) for a in spoke_cover)
        if bought.bit_count() < cost:
            cost = bought.bit_count()
            answer = bought
    return answer


def cover_with_root_payment(family, budget, root_mask, required):
    for left, right in combinations(bits(root_mask), 2):
        paid = left | right | required
        extra = cover(tuple(t for t in family if not t & paid), budget - paid.bit_count())
        if extra is not None:
            return paid | extra
    return None


def check_shape(name, independent, symmetry=False, star_port=False):
    roots = SHAPES[name]
    n = 1 + max(max(t) for t in roots)
    q = len(roots)
    root_masks = tuple(triangle(t) for t in roots)
    f = sum(root_masks)
    bases = tuple((a, b) for a, b in combinations(range(n), 2) if edge(a, b) & f)
    optional = tuple(edge(a, b) for a, b in combinations(range(n), 2) if not edge(a, b) & f)
    types = apex_types(n, bases)
    maps = []
    if symmetry:
        root_sets = set(map(frozenset, roots))
        for permutation in permutations(range(n)):
            if {frozenset(permutation[i] for i in t) for t in roots} == root_sets:
                maps.append(tuple(edge(permutation[a], permutation[b])
                                  for a, b in combinations(range(n), 2)))
    checked_cores = 0
    counters = Counter()
    sizes = Counter()
    examples = {}
    sample_keys = {}
    digest = sha256()
    accepted_keys = []
    free_port_gap_six = []
    leaf_port_gap_six = []
    tight_three = []

    def retain(label, n_tip, core, tips, bought, proof):
        key = (n_tip, core.bit_count() + sum(len(types[x][1]) for x in tips), core, tips)
        if label in sample_keys and key >= sample_keys[label]:
            return
        sample_keys[label] = key
        examples[label] = export_example(roots, n, core, tips, types, bought, proof)

    def visit(core, internal, family, graph_family, tips):
        counters["tested"] += 1
        if pack(graph_family, q + 1) is not None:
            counters["augmented"] += 1
            return
        counters["eligible"] += 1
        sizes[n + len(tips)] += 1
        if name == "two":
            accepted_keys.append((core, tips))
        bought = next((c for b in range(q, 2*q + 1) if (c := cover(family, b)) is not None), None)
        if independent:
            other = independent_cover(n, core, internal, tips, types)
            assert other is not None
            assert (other.bit_count() if other.bit_count() <= 2*q else None) == (
                None if bought is None else bought.bit_count()
            )
        if bought is None:
            counters["fail_cover"] += 1
            actual = independent_cover(n, core, internal, tips, types)
            retain("cover_failure", len(tips), core, tips, actual,
                   "No q+1 packing; exact transversal by exhaustive tip formula.")
            # Supersets cannot give a smaller counterexample in vertex count.
            return
        assert all(bought & t for t in family)
        counters[f"lambda_{bought.bit_count()}"] += 1
        if q == 3 and symmetry and bought.bit_count() == 6:
            tight_three.append({
                "core": core, "tip_type_indices": tips,
                **export_example(roots, n, core, tips, types, bought,
                                 "No four-packing; five-edge cover budget fails."),
            })
        retain(f"minimum_cover_{bought.bit_count()}", len(tips), core, tips, bought,
               "No q+1 packing; smaller transversal budgets fail.")
        digest.update(f"{core}:{tips}:{bought}\n".encode())
        if name == "two":
            support = support_mask(n, core, tips, types)
            # Check each permitted incoming prohibition by buying its root edge.
            ordinary = [
                i for i, root in enumerate(roots)
                if not root_k4(root, n + len(tips), support)
            ]
            for i in ordinary:
                root_mask = root_masks[i]
                for required in bits(root_mask):
                    counters["ordinary_boundary_queries"] += 1
                    payment = cover_with_root_payment(family, 4, root_mask, required)
                    if independent:
                        other = independent_cover(n, core, internal, tips, types,
                                                  required, (root_mask,))
                        assert (payment is None) == (other is None or other.bit_count() > 4)
                    if payment is None:
                        counters["ordinary_boundary_failure"] += 1
                        retain("boundary_failure", len(tips), core, tips, bought,
                               f"Root {i}, required edge mask {required}; no boundary payment.")
                    else:
                        assert payment.bit_count() <= 4 and payment & required
                        assert (payment & root_mask).bit_count() >= 2
                        assert all(payment & t for t in family)
                        digest.update(f"boundary:{i}:{required}:{payment}\n".encode())
            for i, root_mask in enumerate(root_masks):
                for first, second in combinations(bits(root_mask), 2):
                    paid = first | second
                    counters["prescribed_pair_queries"] += 1
                    tail = cover(tuple(t for t in family if not t & paid), 2)
                    if independent:
                        other = independent_cover(n, core, internal, tips, types, paid)
                        assert (tail is None) == (other is None or other.bit_count() > 4)
                    if tail is None:
                        counters["prescribed_pair_failure"] += 1
                        retain("prescribed_pair_failure", len(tips), core, tips, bought,
                               f"Root {i}, required edge mask {paid}; no four-edge cover.")
                    else:
                        assert all((paid | tail) & t for t in family)
                        digest.update(f"prescribed:{i}:{paid}:{tail}\n".encode())
            balanced = independent_cover(n, core, internal, tips, types, doubled=root_masks)
            counters["balanced_queries"] += 1
            if balanced is None or balanced.bit_count() > 4:
                counters["balanced_failure"] += 1
                retain("balanced_failure", len(tips), core, tips, bought,
                       "No at-most-four transversal buying two edges of each root.")
        if star_port:
            support = support_mask(n, core, tips, types)
            is_k4 = [root_k4(root, n + len(tips), support) for root in roots]
            # Root 1 meets roots 0 and 2 at 0 and 3. The port 4 is free.
            required = edge(0, 4) | edge(3, 4)
            counters["free_port_queries"] += 1
            tail = cover(tuple(t for t in family if not t & required), 4)
            if is_k4 == [True, False, True]:
                counters["free_port_two_bad_queries"] += 1
            if tail is None:
                counters["free_port_failure"] += 1
                counters[f"free_port_failure_lambda_{bought.bit_count()}"] += 1
                if bought.bit_count() == 6:
                    free_port_gap_six.append({
                        "core": core, "tip_type_indices": tips,
                        **export_example(roots, n, core, tips, types, bought,
                                         "Affected cover number six; no six-edge free-port payment."),
                    })
                if is_k4[1]:
                    counters["free_port_K4_middle_failure"] += 1
                if is_k4 == [True, False, True]:
                    counters["free_port_two_bad_failure"] += 1
                    retain("free_port_two_bad_failure", len(tips), core, tips, bought,
                           "Both leaves lie in K4; the six-edge free-port payment fails.")
                retain("free_port_failure", len(tips), core, tips, bought,
                       "No six-edge cover buying both root-1 edges incident with vertex 4.")
            else:
                assert all((required | tail) & t for t in family)
                digest.update(f"free_port:{required}:{tail}\n".encode())
            if is_k4 == [True, False, True]:
                counters["two_bad_leaf_states"] += 1
                for required in bits(root_masks[1]):
                    counters["two_bad_leaf_queries"] += 1
                    paid = cover_with_root_payment(family, 6, root_masks[1], required)
                    if paid is None:
                        counters["two_bad_leaf_failures"] += 1
                        retain("two_bad_leaf_failure", len(tips), core, tips, bought,
                               f"Port is root 1; no six-edge payment with edge mask {required}.")
                    else:
                        assert paid.bit_count() <= 6 and paid & required
                        assert (paid & root_masks[1]).bit_count() >= 2
                        assert all(paid & t for t in family)
                        digest.update(f"two_bad_leaf:{required}:{paid}\n".encode())
            # Root 0 meets root 1 at 0. Test an external attachment at 1.
            # Both leaf roots and both of their nonattachment vertices are
            # tested, because a core orbit does not retain a distinguished port.
            for root_index, free_tip in ((0, 1), (0, 2), (2, 5), (2, 6)):
                paid = sum(edge(free_tip, x) for x in roots[root_index] if x != free_tip)
                counters["leaf_port_queries"] += 1
                tail = cover(tuple(t for t in family if not t & paid), 4)
                if tail is None:
                    counters[f"leaf_port_failure_lambda_{bought.bit_count()}"] += 1
                    if bought.bit_count() == 6:
                        leaf_port_gap_six.append({
                            "core": core, "tip_type_indices": tips, "port": free_tip,
                            **export_example(roots, n, core, tips, types, bought,
                                             "Affected cover number six; the leaf-port payment fails."),
                        })
                else:
                    assert all((paid | tail) & t for t in family)
                    digest.update(f"leaf_port:{paid}:{tail}\n".encode())
        for index in range(tips[-1] if tips else 0, len(types)):
            trace, points, cap = types[index]
            if tips.count(index) >= cap:
                continue
            x = n + len(tips)
            pages = tuple(edge(a, b) | edge(a, x) | edge(b, x) for a, b in trace)
            all_pages = tuple(edge(a, b) | edge(a, x) | edge(b, x)
                              for a, b in combinations(points, 2) if core & edge(a, b))
            visit(core, internal, (*family, *pages), (*graph_family, *all_pages), (*tips, index))

    for flags in range(1 << len(optional)):
        core = f | sum(e for i, e in enumerate(optional) if flags >> i & 1)
        if symmetry:
            members = [i for i, e in enumerate(combinations(range(n), 2)) if core & edge(*e)]
            if any(sum(mapping[i] for i in members) < core for mapping in maps):
                continue
        checked_cores += 1
        complete_core = tuple(m for _, m in all_triangle_masks(n, core))
        internal = tuple(m for m in complete_core if m & f)
        visit(core, internal, internal, complete_core, ())
    return {
        "shape": name,
        "types": len(types),
        "core_patterns": 1 << len(optional),
        **({"checked_cores": checked_cores, "core_automorphisms": len(maps)} if symmetry else {}),
        "counts": dict(sorted(counters.items())),
        "eligible_by_order": dict(sorted(sizes.items())),
        "witness_sha256": digest.hexdigest(),
        **({"accepted_key_sha256": sha256(
            "".join(f"{core}:{tips}\n" for core, tips in sorted(accepted_keys)).encode()
        ).hexdigest()} if name == "two" else {}),
        **({"tight_three": tight_three} if q == 3 and symmetry else {}),
        **({"free_port_gap_six": free_port_gap_six,
            "leaf_port_gap_six": leaf_port_gap_six} if star_port else {}),
        "examples": examples,
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--shape", choices=SHAPES, default="two")
    parser.add_argument("--independent", action="store_true")
    parser.add_argument("--symmetry", action="store_true")
    parser.add_argument("--star-port", action="store_true")
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    if args.star_port and args.shape != "path":
        parser.error("--star-port requires --shape path")
    result = check_shape(args.shape, args.independent, args.symmetry, args.star_port)
    suffix = "_symmetry" if args.symmetry else ""
    if args.star_port:
        suffix += "_port"
    outfile = Path(__file__).resolve().parents[1] / "verification" / f"{args.shape}{suffix}.json"
    if args.write:
        outfile.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    else:
        recorded = json.loads(outfile.read_text(encoding="utf-8"))
        assert recorded == json.loads(json.dumps(result))
    print(args.shape, result["counts"], result["eligible_by_order"], flush=True)


if __name__ == "__main__":
    main()
