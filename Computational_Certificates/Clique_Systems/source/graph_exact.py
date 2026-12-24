"""Exact triangle packing, edge covering, and conflict-clique partition."""
from functools import lru_cache
from itertools import combinations


def edge_index(n):
    return tuple(combinations(range(n), 2))


def face_masks(n, edges):
    ids = {edge: 1 << i for i, edge in enumerate(edge_index(n))}
    out = []
    for triangle in combinations(range(n), 3):
        mask = sum(ids[e] for e in combinations(triangle, 2))
        if mask & edges == mask:
            out.append(mask)
    return tuple(out)


def conflicts(faces):
    return tuple(sum(1 << j for j,t in enumerate(faces) if t & s) for s in faces)


@lru_cache(maxsize=100000)
def packing(faces):
    if not faces:
        return ()
    chosen = (faces[0],) + packing(tuple(t for t in faces[1:] if not t & faces[0]))
    rest = packing(faces[1:])
    return max(chosen, rest, key=len)


@lru_cache(maxsize=100000)
def cover(faces):
    if not faces:
        return ()
    pivot = faces[0]
    candidates = []
    while pivot:
        bit = pivot & -pivot
        candidates.append((bit,) + cover(tuple(t for t in faces if not t & bit)))
        pivot ^= bit
    return min(candidates,key=len)


def clique_partition(faces):
    adj = conflicts(faces)

    def parts(chosen, available):
        yield chosen
        while available:
            bit = available & -available
            available ^= bit
            yield from parts(chosen | bit, available & adj[bit.bit_length()-1])

    @lru_cache(maxsize=None)
    def minimum(state):
        if not state:
            return ()
        roots = state & -state
        if all(adj[i] & state == state for i in range(len(faces)) if state >> i & 1):
            return (state,)
        possible = ((part,) + minimum(state ^ part)
                    for part in parts(roots, (state ^ roots) & adj[roots.bit_length()-1]))
        return min(possible,key=len)

    result = minimum((1 << len(faces))-1)
    return tuple(tuple(f for i,f in enumerate(faces) if state >> i & 1) for state in result)
