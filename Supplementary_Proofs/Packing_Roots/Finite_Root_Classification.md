# Two- and three-root components

**PROVED, with finite certificates.** In any finite simple graph, if a component \(\mathcal Q\) of the vertex-intersection graph of a maximum triangle packing has two or three roots, then
\[
\tau(\mathcal A_{\mathcal Q})\le 2|\mathcal Q|.
\]
The cover may purchase any edge of the graph. The two-root bound is sharp: \(K_5\) with roots \(012,034\) has affected cover number four. The three-root bound is sharp as well, by the explicit six-edge-optimum instances in the certificate files. Private pages · Budget transfer · Finite replay.

## 1. Definitions and the obstruction inequality

Fix a maximum packing \(P\), a nonempty component \(\mathcal Q\), and put \(q=|\mathcal Q|,\ S=\bigcup_{T\in\mathcal Q} V(T),\ F=E(\mathcal Q)\). Let \(\mathcal A=\{U:E(U)\cap F\ne\varnothing\}\); write \(\lambda=\tau(\mathcal A)\). An edge meeting \(S\) cannot be used by \(P\setminus\mathcal Q\), since those triangles have disjoint vertex sets from \(S\). In particular, every affected triangle is compatible with \(P\setminus\mathcal Q\). Hence \(\nu(\mathcal A)=q\) and \(\nu(G-F)=\nu(G)-q\). For the last equality, the other packed members survive, and any packing of \(G-F\) can be augmented by all \(q\) roots.

For an edge-minimal strict counterexample of rank \(k\), minimality gives \(\tau(G-F)\le2(k-q)\) for this nonempty \(F\). Adding a minimum \(\mathcal A\)-transversal gives
\[
2k+1=\tau(G)\le\tau(G-F)+\lambda\le 2(k-q)+\lambda.
\]
Thus \(\lambda\ge2q+1\). This proves the requested localization directly; it does not depend on an unavailable document. To justify the starting equality, for a single edge \(e\), \(2k+1\le\tau(G)\le1+\tau(G-e)\le1+2\nu(G-e)\le2k+1\).

## 2. Complete classification for two roots

Write the roots as \(vab,vcd\), and let \(X\) be the set of present edges between \(\{a,b\}\) and \(\{c,d\}\). All other edges on \(S=\{v,a,b,c,d\}\) belong to \(F\).

| Family | Existence | Exact trace on \(F\) |
|---|---|---|
| Roots \(vab,vcd\) | Always | Their own three edges |
| Cross-root triangles \(vxy\), \(x\in\{a,b\}\), \(y\in\{c,d\}\) | \(xy\in X\) | \(\{vx,vy\}\) |
| Internal single-root pages \(aby\), \(y\in\{c,d\}\) | \(ay,by\in X\) | \(\{ab\}\) |
| Internal single-root pages \(cdx\), \(x\in\{a,b\}\) | \(cx,dx\in X\) | \(\{cd\}\) |
| Pages \(xyt\) with \(t\notin S\) | \(xy\in F\), \(x,y\in N(t)\) | \(\{xy\}\) |

All ten triples within \(S\) occur as candidates in the first four rows. Every triangle outside \(S\) that is affected has exactly one outside vertex. In particular an affected cross-root triangle never has an outside vertex. The triangles not using \(F\) do not enter the covering target, but the search includes any such triangle present in the compressed support when testing packing maximality.

## 3. An exact finite reduction, for every fixed \(q\)

This argument applies to all roots in a connected component and allows \(K_4\)'s. For each outside vertex \(t\), define its trace
\[
D_t=\{xy\in F:x,y\in N(t)\}.
\]
Discard vertices with empty trace. Keep every edge of \(G[S]\). At an outside vertex keep only spokes to endpoints of its trace; discard all edges between outside vertices. This rebuilds exactly the affected triangles before any vertex truncation. The trace is closed under this operation: \(F[V(D_t)]=D_t\), since all its endpoints were neighbours of \(t\). The possible types \(D_t\) are exactly the nonempty traces obtained by running over subsets of \(S\) and deduplicating. Each retained edge has an endpoint in \(S\). Thus every packing in the rebuilt graph is compatible with the original \(P\setminus\mathcal Q\), even if it uses triangles not in \(\mathcal A\). The rebuilt graph has packing number exactly \(q\).

**Multiplicity rule.** For each trace type \(D\) keep at most \(\Delta(D)\) outside vertices of that type, where \(\Delta\) is maximum degree of the trace graph on its endpoints. The truncated graph still has packing number \(q\) and the same affected cover optimum \(\lambda\). More strongly, this holds with any lower purchasing requirements on subsets of edges of \(F\), such as buying a specified edge or at least two edges of a prescribed root.

To prove this, a cover of the original family restricts to one of the truncated family, ignoring edges that meet no retained triangle. Conversely consider a cover of the truncated family, and a type truncated to \(\Delta=\Delta(D)\) tips. Let \(B\subseteq D\) be the bases not bought. At each retained tip, the purchased spokes must form a vertex cover of \(B\); one spoke covers at most \(\Delta\) of its edges. Across the \(\Delta\) tips at least \(|B|\) spokes have been purchased. Replace these purchases by all missing bases \(B\). These spokes affect only triangles at their own tips in the affected family, so no other affected triangle is lost. Do this for each truncated type in turn. The operation only adds core purchases, so vertex-cover requirements checked before any operation remain valid. It preserves lower purchasing requirements and makes all discarded pages covered. The rebuilt graph is a subgraph containing the roots, so the packing number remains \(q\).

**Size bound.** A root either has private pages on at most one root edge, or has private pages on at least two edges and all its private pages have one common tip, by the separate private-page proof. Let \(b\) count roots of the first kind. At most \(q-b\) outside tips are used by roots of the second kind. Every other trace is a nonempty subset of at most \(b\) distinguished edges. The sum of their caps is bounded by the sum of subset sizes, \(b2^{b-1}\), interpreted as zero for \(b=0\). Since a connected sequence of roots starts with three vertices and adds at most two per root, the truncated graph has at most
\[
2q+1+(q-b)+b2^{b-1}
\]
vertices. At \(q=2\) the number of outside tips is at most four. At \(q=3\) it is at most twelve. These bounds describe the compressed support, not the order or codegree of the original graph.

## 4. Cover computation and completeness of the finite check

Fix a core \(G[S]\) and the multiplicities of its tip types. For any paid core set \(C_0\) that covers the affected internal triangles, the minimum total paid edges with that core purchase is exactly
\[
|C_0|+\sum_t \tau_v(D_t-C_0).
\]
Here \(\tau_v\) denotes minimum vertex cover. Once \(C_0\) is fixed, the only remaining way to meet the page on base \(xy\in D_t-C_0\) is to buy \(xt\) or \(yt\). The spokes of distinct tips are disjoint as edge resources. This exact formula includes every allocation across roots and permits all useful edges outside \(F\). It is the independent cover algorithm for the two-root check. The primary algorithm checks cover budgets by branching on the three edges of an uncovered triangle. Induction on the budget proves the recursion exact: every cover must buy an edge of that triangle, and buying it removes exactly the covered constraints.

The search runs over every subset of the nonroot edges of the core. It then adjoins nondecreasing tip types with counts bounded by their degree caps. For each prefix it reconstructs all triangles in the compressed graph. A prefix with a \((q+1)\)-packing cannot extend to a valid support, so the branch stops. The packing decision tests each possible first triangle and recursively seeks the remaining triangles in its disjoint suffix, in a fixed order. Every packing has such an ordered representation. The retained states contain the prescribed roots, and the exact exclusion of a \((q+1)\)-packing certifies that the roots form a maximum packing. Their vertex-intersection graph is connected by the chosen root shape, so it is one whole component of that packing.

For \(q=3\), the only root shapes up to relabelling are an intersection path, three pairwise intersecting roots with a common vertex, or three pairwise intersecting roots with distinct shared vertices. A path has two shared vertices, which must differ. A triangle of roots has three shared vertices unless one repeats, in which case all three coincide. These cases supply the root templates in the program. Where symmetry is used, only core labellings related by permutations preserving the unordered root set are identified. Such a permutation also maps the entire tip-type space, with its caps, bijectively to itself. No constraint is lost.

## 5. Results of the finite proof

| Root shape | Tested prefixes | Accepted rank-\(q\) states | Exact affected covers over accepted states |
|---|---:|---:|---|
| Two roots | 1,920 | 281 | 226 of size 2, 53 of size 3, 2 of size 4 |
| Three-root path | 1,407,517 | 121,942 | 108,280 of size 3, 12,932 of size 4, 721 of size 5, 9 of size 6 |
| Three-root common hub, reduced core orbits | 429,879 | 34,011 | 32,547 of size 3, 1,383 of size 4, 79 of size 5, 2 of size 6 |
| Three-root cycle with distinct intersections | 42,680 | 4,668 | 4,101 of size 3, 549 of size 4, 18 of size 5 |

The two-root family has 16 labelled core patterns and 18 tip types. The independently constructed search runs across all multisets of at most four tips and uses a direct triple-packing test and the tip-cover formula. It matches the canonical key fingerprint, the exact cover histogram, and all ordinary-root boundary checks. The common-hub three-root result also has a labelled, unsymmetrized run with 490,286 accepted states and none requiring a seventh edge. Each three-root path has at most seven core vertices; the distinct-intersection cycle uses six. Exact witness fingerprints and selected adjacency lists are in verification, and all commands are in the audit.

For the strict-counterexample application, choose \(P_F=\mathcal Q\) and use the lifted cover above for \(C_F\). Both purchases and appended packing refer to the original \(G-F\). They meet all affected triangles and are compatible with every residual optimum. Thus no component of a maximum packing of a strict edge-minimal counterexample can have two or three roots. ∎
