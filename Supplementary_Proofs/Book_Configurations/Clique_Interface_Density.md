# Dense interfaces forced by edge minimality

**Scope.** This chapter concerns the specified maximum-packing profile. A claim requiring a finite case table is conditional on the stated finite inputs, unless a replay is identified in the reproduction guide. No claim in this chapter is a premise for the unrestricted deductions of the manuscript.


Let \(G\) be edge-minimal with \(\tau(G)>2\nu(G)\), and put \(k=\nu(G)\). Then \(\tau(G)=2k+1\): deleting an edge lowers the cover number by at most one, the residual satisfies Tuza, and its packing number is at most \(k\). In particular, deleting \(d\) edges leaves packing number at least \(k-\lfloor(d-1)/2\rfloor\).

For a clique \(Q\), its interface \(I\) consists of its edges that lie in at least one triangle outside \(Q\). Let \(C\) be any optimal cover of \(Q\). The graph \(G-C\) has no internal triangle of \(Q\). Hence any packing of \(G-C\) uses edges of \(Q\) only in \(I\setminus C\). For one such packing \(P'\), put \(F=E(P')\cap E(Q)\). Every internal packing in \(Q-F\) appends to \(P'\). Consequently the following restrictions are on interfaces actually used by packing witnesses, as well as on the full interface.

## Private four-cliques

For any opposite pair \(C\) the residual has a packing \(P'\) of size \(k\). Thus \(Q-F\) has no triangle. A triangle cover in \(K_4\) either contains an opposite pair, or contains no opposite pair and consists of a subset of a star or of a triangle. A star fails to hit the triangle on its other three vertices. The triangle case requires all three sides, but \(F\subseteq E(Q)\setminus C\), a four-cycle, which contains no triangle. Hence \(F\) contains an opposite pair distinct from \(C\).

This holds for each of the three choices of \(C\). Therefore at least two distinct opposite pairs belong entirely to \(I\). Their union is a four-cycle. In particular at least two edges of any packed root inside this clique are exposed to external triangles, because a triangle in \(K_4\) contains exactly two edges of each four-cycle.

## Canonical five-cliques

Choose any \(2+3\) bipartition of \(Q\), and buy its four within-part edges as \(C\). The residual has a packing \(P'\) of size at least \(k-1\). Thus \(Q-F\) cannot pack two triangles. In particular, **every two-triangle packing in \(Q\) uses an interface edge across every \(2+3\) cut**. The argument allows every cut, including cuts whose covers do not retain the two canonical spines. It uses edge minimality of \(G\), not whether the four purchased edges are part of a fixed global cover.

This cut property is equivalent to the noninterface edges forming a matching. If two noninterface edges are \(va,vb\), take the cut with \(\{a,b\}\) as its side of size two. For the remaining vertices \(c,d\), the triangles \(vab,vcd\) are edge-disjoint, and their only cut edges are \(va,vb\), contradicting the cut property. Conversely, two disjoint triangles in \(K_5\) share one vertex \(v\), whose four incident edges belong to their union. Every \(2+3\) cut puts at least two neighbours of \(v\) across from it. Those cut edges share \(v\) and cannot both be noninterface edges of a matching. Thus \(|I|\ge8\), and at least three of the four canonical hub spokes have external triangles.

## Application to the four-page switch

Fix the original maximum packing and the two-page classification. If an exposed packed edge of a private \(K_4\) or an exposed hub spoke of a canonical \(K_5\) occurs in an outside triangle, that triangle must use a short-root edge or an ample spine outside the given block. In fact the block contains no outside packed edge. If the outside triangle used only the specified packed edge, it would be a private page outside its prescribed private family. Otherwise the two-page crossing theorem applies, and the canonical exception cannot contain an outside triangle using that specified packed edge. The specified edge is not a spine. A spine of the same block cannot be another edge of an outside triangle, since two edges in the clique would put all three vertices there.

The attached blocks in the page-selection obstruction have only one interface edge, so these constructions cannot realize the strict interface restrictions. A damaged private clique in a strict counterexample supplies at least two packed edges with outside requests of the stated kind, and a damaged canonical pair supplies at least three. For a given deleted clique cover the argument also gives a real residual packing realizing the stated avoidance obstruction. It does not yet align the exterior requests or residual packings of different blocks with the four selected book pages.
