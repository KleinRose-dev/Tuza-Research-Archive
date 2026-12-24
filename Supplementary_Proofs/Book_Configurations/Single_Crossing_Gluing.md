# Gluing across one crossing triangle

**Scope.** This chapter concerns the specified maximum-packing profile. A claim requiring a finite case table is conditional on the stated finite inputs, unless a replay is identified in the reproduction guide. No claim in this chapter is a premise for the unrestricted deductions of the manuscript.


Let \(P\) be a maximum triangle packing of a finite simple graph \(G\), and partition it into nonempty parts \(P_1,\ldots,P_m\), \(m\ge2\). Put \(F_i=E(P_i)\), \(r_i=|P_i|\) and \(H_i=G-E(P\setminus P_i)\). Every triangle meets \(E(P)\), so the triangles of \(H_i\) are exactly those whose nonempty packed-edge trace belongs entirely to \(F_i\). Let \(S_i\) be the union of their edges. The rank of \(H_i\) is exactly \(r_i\), since it contains \(P_i\) and any packing in it appends to \(P\setminus P_i\).

## The certificate theorem

Assume exactly one triangle \(U\) has a trace meeting multiple parts. Assume \(\tau(H_i)\le2r_i\) and every proper edge-deleted subgraph of every \(H_i\) satisfies Tuza. Call an edge shared if it occurs in at least two support sets \(S_i\). Assign each shared edge to one of its supporting parts as a keeper, and set

\[
X_i=(E(U)\cap S_i)\ \cup\
\{e\in S_i:e\text{ is shared and its keeper is different from }i\}.
\]

**Theorem 1.** If the keepers can be chosen with \(|X_i|\le2\) for every \(i\), and whenever \(|X_i|=2\) and \(X_i\cap E(U)=\varnothing\) at least one of its members is absent from every minimum cover of \(H_i\), then \(\tau(G)\le2\nu(G)\).

**Proof.** If one side has slack \(\tau(H_i)\le2r_i-1\), buy any edge of \(U\) along with all local minimum covers. If a local minimum cover buys an edge of \(U\), choose it and use the other minimum covers. If a shared edge belongs to some minimum cover on each of two sides, choose both, pay for \(U\), and use the common purchase to save one unit. In each case the total is at most \(2\sum_i r_i\).

It remains to rule out the case that all sides are tight, no local minimum cover buys any edge of \(U\), and each shared edge is purchasable optimally on at most one side. In a tight graph \(H\) of rank \(r\) under the proper-subgraph assumption, any one edge is avoidable by a maximum packing: \(\tau(H-e)\ge2r-1\) forces rank at least \(r\). A pair \(e,f\) is jointly avoidable if some member is absent from every minimum cover of \(H\). Indeed, if rank dropped then \(\tau(H-\{e,f\})\le2r-2\); adding both edges would give a minimum \(H\)-cover containing both. Thus each side has a maximum packing avoiding \(X_i\). Only the keeper can use a shared edge, and all chosen packings avoid \(U\). Combining them and appending \(U\) gives \(\sum_i r_i+1\) disjoint triangles, impossible. ∎

For the two-edge queries it actually suffices that no minimum cover contains the pair simultaneously. The proof uses the explicit operation of adding both edges to a smaller cover.

## A structural two-side corollary

**Theorem 2.** If there are two parts and their supports share at most one physical edge, then \(\tau(G)\le2\nu(G)\) under the preceding assumptions.

**Proof.** Each part sees at least one edge of \(U\), from its own packed trace, and at most two, because a packed trace edge of the other part was deleted. If the supports are disjoint there is nothing to assign. If their only common edge lies in \(E(U)\), both packings already avoid it. If their common edge \(f\) lies outside \(E(U)\), their portions of \(E(U)\) are disjoint; one part sees only one crossing edge. Charge \(f\) to that part by making the other its keeper. Every set \(X_i\) has size at most two and each two-edge query contains an edge of \(U\). Apply Theorem 1. ∎

**Consequences under strict edge minimality.** Every maximum packing has connected trace graph. Otherwise partition its trace components into two nonempty parts; both proper residuals satisfy Tuza and there is no crossing triangle, so the covers combine. Moreover, any partition with exactly one crossing triangle requires at least two shared support edges, both residual graphs tight, no minimum cover of either residual meeting the crossing triangle, and no shared edge simultaneously purchasable optimally in both. Edge minimality supplies the proper-subgraph assumptions directly. These restrictions have no root-count bound.

A participating side having all its supported edges eligible for optimal purchase already contradicts the forbidden-edge condition, since it contains a packed edge of \(U\). In particular a side with only \(K_4/K_5\) support components cannot occur: a \(K_4\) edge belongs to an opposite-pair cover, and a \(K_5\) edge can be placed on the paid side of a \(2+3\) cut.

## A matching test for the general allocation

Run the three cover-success checks first. In the remaining case each shared edge is eligible for optimal purchase on at most one side. Require that side to be its keeper if it exists; otherwise any supporting side can be keeper. This ensures that every shared edge a packing is required to avoid, other than edges already in \(U\), is forbidden in local minimum covers. Edges of \(U\) consume only their original slots. For part \(i\), let \(b_i=|E(U)\cap S_i|\) and \(d_i\) count its shared edges outside \(E(U)\). Each part needs a lower keeper quota \(\max(0,b_i+d_i-2)\). This criterion applies when all \(b_i\le2\).

Create that many labelled slots per part. Connect each shared edge token outside \(U\) to all slots of its permissible keepers. A matching saturating all slots is equivalent to meeting the lower quotas: matching edges choose their keepers, and unmatched edge tokens can go to any permissible keeper. Conversely take the requisite number of tokens already assigned to each part. This is an exact reduction of the restricted allocation test, and it works at arbitrary packing rank.

The first unresolved implication is that a separator with sufficiently few crossings and allocatable physical overlap must exist, or that jointly avoiding more than two charges is possible on some side. Even one crossing triangle does not bound overlap under the maximum-packing hypothesis alone. See the counterexample family.
