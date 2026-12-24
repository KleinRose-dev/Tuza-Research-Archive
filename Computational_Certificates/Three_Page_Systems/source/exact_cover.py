"""Exact minimum cover by branching on the edges of an uncovered triangle."""
from functools import lru_cache


def minimum_cover(faces):
    @lru_cache(maxsize=None)
    def solve(remaining):
        if not remaining:
            return ()
        return min(
            ((edge,) + solve(tuple(face for face in remaining if edge not in face))
             for edge in sorted(remaining[0])),
            key=len,
        )

    return solve(tuple(faces))
