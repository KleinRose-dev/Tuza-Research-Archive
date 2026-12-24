# Pinned local covers and Hall gluing

**Scope.** This chapter concerns the specified maximum-packing profile. A claim requiring a finite case table is conditional on the stated finite inputs, unless a replay is identified in the reproduction guide. No claim in this chapter is a premise for the unrestricted deductions of the manuscript.


For a maximum packing \(P\), use \(H_i=G-E(P\setminus P_i)\) for any partition into nonempty parts. Thus the rank in part \(i\) is \(r_i=|P_i|\), and its internal family comprises exactly the triangles whose packed-edge trace is entirely in that part. A part is **pin-capable** if its internal triangles have a cover of size at most \(2r_i\) containing any one specified edge of its packed roots.

**Theorem 1.** Every part with at most three roots is pin-capable.

For a singleton, its internal family is the root and the private pages on its edges. If there is at most one private base, purchase it and the specified edge. If there are two or three private bases, the pages have one common tip by maximum-packing replacement, and lie on a \(K_4\) with the root. The opposite pair containing the specified edge covers them.

For two connected roots, the compression preserves the existence of a cover with any required paid root edge: the lifting operation only adds core purchases and removes tip spokes. The two-root checker uses the independently keyed finite domain of 281 states. If the minimum cover is at most three, the pin can be added. The remaining two states each admit a four-edge cover containing every prescribed edge, checked individually by exact edge-cover recursion. The supplied independent core-plus-tip optimization also checks all 1,686 queries to this property. For three connected roots the affected cover is at most six. With cover number at most five the pin costs at most one extra. In every tight triple profile, the affected family is the face families of edge-disjoint \(K_4\)'s and \(K_5\)'s, and each root edge belongs to one. Each such edge can be included in a minimum cover of that clique, by an opposite pair or a \(2+3\) cut. The argument for disconnected roots applies to their vertex-intersection components separately; no triangle traces into two such components.

**Theorem 2.** For any partition into pin-capable parts, construct a bipartite graph whose left side is the set of actual crossing triangles, whose right side is the parts, and whose adjacencies are packed-edge traces. If a matching saturates the crossing triangles, then \(\tau(G)\le2\nu(G)\).

For each matched crossing triangle, select any edge of its trace in the assigned part and make that edge the part's one pin. Unmatched parts use their ordinary payment. The union meets internal triangles by the definition of each part, and every crossing triangle by its matched pin. Its size is at most \(2\sum_i r_i\). The very same argument, carried out inside \(G-E(P\setminus Q)\) for a union \(Q\) of trace components, gives a cover for deletion of \(E(Q)\) in the original graph.

In particular the incidence graph can be an arbitrary forest: each crossing triangle has degree at least two. For any nonempty set of crossing triangles \(A\), the induced bipartite subgraph on \(A\cup N(A)\) is a forest with at least \(2|A|\) edges and at most \(|A|+|N(A)|-1\), so \(|N(A)|>|A|\). Hall yields the required matching. This admits three-way traces, unbounded packing size, and \(K_4\) roots even at internal positions.

The general implication that some maximum packing admits a successful such partition with parts of size at most three is false. A sharp obstruction to that approach is recorded separately in the \(K_6\) example. That failure concerns this one-charge-per-part matching test; the cover number of \(K_6\) is six.
