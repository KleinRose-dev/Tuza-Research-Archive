# Actual payment and simultaneous deletion

**Scope.** This chapter concerns the specified maximum-packing profile. A claim requiring a finite case table is conditional on the stated finite inputs, unless a replay is identified in the reproduction guide. No claim in this chapter is a premise for the unrestricted deductions of the manuscript.


Let \(G\) be edge-minimal strict, \(k=\nu(G)\), and \(s-l=1\). Every choice of the original two-page block payments attains its allocated cost \(2k+1\). Otherwise its union contradicts \(\tau(G)=2k+1\). Hence no local purchases coincide and every purchased edge is essential in the resulting cover \(C\).

For **every** \(X\subseteq C\), one has \(\tau(G-X)=2k+1-|X|\). The upper bound is \(C-X\) and the lower bound comes from adding \(X\) to a residual cover. Thus for every nonempty \(X\subseteq C\) the deletion inequality takes equality, \(2L(X)+\sigma(X)=|X|-1\). Conversely equality for any \(X\) yields a minimum cover containing \(X\), by adding \(X\) to a residual minimum cover. For two edges in \(C\), their deletion preserves rank and gives slack one. A bought triangle leaves a tight residual of rank \(k-1\). The six edges of two disjoint bought triangles leave slack one and rank \(k-2\), by appending the pair and using the exact deletion inequality. These equalities concern subsets of one physical cover. They do not justify adding slacks associated with different choices or deletions.

For simultaneous cover operations, normalize each as removing \(R_i\subseteq C\) and adding \(A_i\subseteq E(G)\setminus C\). Put \(R=\bigcup R_i\) and \(A=\bigcup A_i\). The actual saving is \(|R|-|A|\), and feasibility is equivalent to \(E(T)\cap C\nsubseteq R\) for every triangle \(T\) disjoint from \(A\). This counts neither removed nor paid edges twice. For packing operations, remove a root set \(B\) and use a set \(Q\) of actual new triangles. A gain requires \(Q\) pairwise edge-disjoint and disjoint from the retained \(E(P\setminus B)\), with \(|Q|>|B|\). These tests do not imply existence of a profitable collection of operations.

The short-root proof supplies actual compatible simultaneous savings of any size supported by its independent short-root selections. In the smallest still-unresolved unit regime, \(l=2\) and \(s=3\), all shorts are empty and each of their directions requires a request through an unpaired book. The deletion equalities alone have not been shown inconsistent with this regime.

## Simultaneous deletion of short roots

Let \(J\) be any subset of short roots, \(t=|J|\), and put \(H=G-E(J)\). Then \(\nu(H)=k-t\): the retained roots give the lower bound, and any residual packing can append all deleted roots. Every surviving triangle keeps its original trace, since triangles using any deleted edge are absent. In particular the private-page lists of the retained roots are unchanged. A private page of a retained root avoids every other packed edge. Canonical pairs survive with their full page families because no nonshort root was removed.

For a strict graph of deficit \(d=s-l\), the following holds simultaneously for every \(J\):
\[
2(k-t)+1-t\ \le\ \tau(H)\ \le\ 2(k-t)+d-t .
\]
The lower bound purchases the \(3t\) deleted edges back. The upper bound is the two-page cover with the preserved profile and \(s-t\) shorts. At unit deficit every such residual attains both bounds. Deleting any one short gives a tight residual with the same good blocks. Deleting all shorts gives rank \(k-s\) and cover number \(2(k-s)-l\). A one-edge saving from the explicit payment in any one of these residuals would already contradict the original unit case. For general \(d\), saving \(d\) would suffice. This permits choosing which short roots to retain without an unproved stability hypothesis on the private-page profiles.
