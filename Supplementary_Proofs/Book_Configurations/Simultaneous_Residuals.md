# Simultaneous residual packings for all standard payments

**Scope.** This chapter concerns the specified maximum-packing profile. A claim requiring a finite case table is conditional on the stated finite inputs, unless a replay is identified in the reproduction guide. No claim in this chapter is a premise for the unrestricted deductions of the manuscript.


Let \(G\) be an edge-minimal strict counterexample with a unit-deficit maximum packing. Write \(g\) for the number of packed roots in standard blocks, counting a canonical pair as two, \(l\) for the unpaired books and \(s=l+1\) for the shorts. Thus \(k=g+l+s\). Choose any of the two-page payments simultaneously over the standard blocks. Pay every unpaired spine and every short edge as well. By the two-page theorem their union is a cover of size at most \(2k+1\), so equality holds. In particular these physical purchases are all distinct, and every subset \(X\) of them satisfies
\[
\tau(G-X)=2k+1-|X|.
\]
The lower bound follows by buying back \(X\), and the upper bound comes from retaining the other purchases. The argument applies to every permissible choice of standard payments separately.

## A single outside packing for a whole collection of blocks

Choose any \(m\) private \(K_4\) blocks, and delete the chosen opposite pair in each of them in one set \(X\). The residual has a packing \(P'\) of size \(k-m+j\) for some \(j\ge1\). No triangle of \(P'\) is internal to any of the selected blocks. In each chosen block let \(F_Q=E(P')\cap E(Q)\). The chosen blocks are pairwise edge-disjoint: otherwise selecting opposite pairs that both buy a common edge would lower the original unit budget. Therefore any collection of triangles, one from each selected \(Q-F_Q\) that still contains a triangle, can be appended simultaneously to \(P'\). At least \(j\) selected blocks must have no triangle left in \(Q-F_Q\), or this would augment. In each of those blocks \(F_Q\) contains an opposite pair different from the pair deleted in \(Q\). This follows because \(F_Q\) is a transversal of \(K_4\) contained in the four-cycle complementary to the deleted pair. Hence one actual packing, avoiding all purchased pairs, supplies the blocking outside edges in at least \(j\) blocks. The statement does not combine packings obtained from different deletions.

## Residual packings constrained to short roots

Delete every standard payment and every unpaired spine. Also delete all three edges of each member of an arbitrary set of \(t\) short roots. The deletion has size \(2g+l+3t\). When it is nonempty, the resulting graph \(H_t\) satisfies
\[
\tau(H_t)=l+2s+1-3t,\quad
\nu(H_t)\ \ge\ s+\left\lceil\frac{l+1-3t}{2}\right\rceil .
\]
Here the cover identity is obtained directly as
\[
2k+1-(2g+l+3t)=l+2s+1-3t .
\]
The packing inequality follows by minimality and integrality, or by applying the simultaneous deletion inequality. Every triangle of \(H_t\) meets at least one of the \(s-t\) retained shorts. Indeed the undeleted purchases of the original cover consist solely of edges of those shorts. Thus the bound concerns an actual packing of triangles using those physical edges, even if an original crossing is incident with several shorts.

In the four-book branch this yields, for every simultaneous standard payment, at least eight disjoint triangles meeting the five shorts after all four book spines and all standard payments are deleted. After deleting an arbitrary one of the shorts as well, at least six disjoint triangles must still meet the four surviving shorts. In particular the local core with no six-triangle spine-free packing cannot by itself supply the global eight-triangle witness required under strictness. This isolates a source of additional triangles in the full graph to be used in the page-switch argument.

To close the switch one would need to show that these residual packing witnesses force compatible choices of the four pages or produce a single packing gain in the original graph. The witnesses avoid the same physical payments within each deletion, but they have not been shown to avoid the free sides of the four new pages. The simultaneous \(K_4\) argument also does not force its blocking blocks to be the blocks touched by those pages.
