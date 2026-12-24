"""Exact maximum packing by include/exclude on triangles."""
from functools import lru_cache


def maximum_packing(faces):
    @lru_cache(maxsize=None)
    def solve(remaining):
        if not remaining:
            return ()
        first, *tail = remaining
        selected = (first,) + solve(tuple(face for face in tail if not (face & first)))
        skipped = solve(tuple(tail))
        return max(selected, skipped, key=len)

    return solve(tuple(faces))
