# Exact multirequest payment and a short-root deficit test

**Scope.** This chapter concerns the specified maximum-packing profile. A claim requiring a finite case table is conditional on the stated finite inputs, unless a replay is identified in the reproduction guide. No claim in this chapter is a premise for the unrestricted deductions of the manuscript.


## 1. Packed parts and exact assignment

Use a maximum packing \(P\), any partition into nonempty parts \(P_i\), and \(F_i=E(P_i)\). The internal family \(\mathcal T_i\) is the set of triangles of \(G-E(P\setminus P_i)\). Equivalently its nonempty packed-edge trace is contained in \(F_i\). Write \(\mathcal X\) for the remaining triangles. Let \(S_i=F_i\cup\bigcup_{T\in\mathcal T_i}E(T)\). For a request \(R\subseteq F_i\), the exact local profile and its increment are
\[
\phi_i(R)=|R|+\tau(\{T\in\mathcal T_i:E(T)\cap R=\varnothing\}),\qquad
\delta_i(R)=\phi_i(R)-\phi_i(\varnothing).
\]
This identity holds by buying \(R\) and then covering the surviving family. It also proves monotonicity and the increment bounds \(0\le \phi_i(R\cup\{e\})-\phi_i(R)\le1\).

Let \(\mathcal C_i\) be the family of inclusion-minimal edge covers of \(\mathcal T_i\) in \(S_i\). Take binary variables \(x_e\) for actual purchased edges and \(y_{i,C}\) for local columns \(C\in\mathcal C_i\). Minimize \(\sum_e x_e\), subject to
\[
\sum_{C\in\mathcal C_i}y_{i,C}=1,\qquad
x_e\ge y_{i,C}\quad(e\in C),\qquad
\sum_{e\in E(U)}x_e\ge1\quad(U\in\mathcal X).
\]
If local pin requests are also imposed, add \(x_e=1\) for requested edges. A feasible solution covers every internal and crossing triangle. Conversely every cover contains some minimal local column for each internal family, so the integer optimum is exactly \(\tau(G)\) without pins. Thus the unrestricted model is an exact representation, and an existence proof for its budget is still the original conjecture. Allowing \(x_e\) to be shared counts a common edge once. Using only one numerical profile per part and adding those numbers may overcount, and restricting the crossing variables to packed edges can exclude actual cheaper covers.

As a sufficient construction, assign each crossing triangle to a part with one of its packed edges \(e\) and collect the requested edges into \(R_i\). If \(\sum_i\phi_i(R_i)\le2\nu(G)\), selecting those local covers works. Ordinary Hall is the special case in which the matching supplies at most one pin to each part and each part is pin-capable. Sharing a purchased edge can help beyond this sufficient test.

**Refuted: profiles are submodular or supermodular.** In \(K_4\), take a single root \(abc\). Minimum covers are opposite pairs, so \(\delta\) is zero on a singleton, one on two adjacent root edges, and one on all three edges of the face. For submodularity, take two distinct singletons. For supermodularity, take two distinct two-edge subsets of the face: each has increment one, the union has one and the intersection has zero. These are actual packed-edge requests in one maximum-packing part.

## 2. Computable completion after the two-page theorem

Use the classification and actual purchases from the two-page proof, except buy just the spine on each short root with one private page, and any one edge on an empty root. Let \(D\) be the union of these purchases. It covers every root and every private page. If \(s,l\) have their meanings in that proof,
\[
|D|\le 2\nu(G)-s-l.
\]
Every uncovered crossing triangle has at least one packed edge on a short root, and that edge cannot be its already-bought edge. For each uncovered triangle \(U\), let \(B_U\) be its nonempty set of unpaid short-root edges. Let \(W\) be the set of all unpaid short-root edges, with \(|W|=2s\) minus any purchases already in \(D\) through another part. This defines a finite set system, with every resource an actual edge of \(G\). A subset of \(W\) completes \(D\) exactly when it meets all sets \(B_U\). The actual remaining budget is \(b=2\nu(G)-|D|\ge s+l\). The test is restricted to completions of \(D\) using \(W\); it is not an equivalence to unrestricted gluing.

Two consequences give independently testable conditions.

1. If the packing is in a strict counterexample, put \(d'=|D|+|W|-2\nu(G)\); then \(1\le d'\le s-l\). For \(d'=1\), **each edge in \(W\)** is the unique member of some \(B_U\); otherwise omit that edge from \(W\) and retain a cover of size \(2\nu(G)\). More generally every \(d'\)-subset of \(W\) contains some \(B_U\), by the same omission argument. For \(d'=2\), among edges with no singleton witness every pair itself must have a binary witness.
2. A stronger polynomial test fixes one of the two remaining short-root edges to buy at each root. If both are unpaid this is a Boolean variable, with positive and negative literals denoting the two choices. Edges already paid through a different part have their literal set true and need no extra purchase. The uncovered triangles give clauses of size one, two, or three. If no ternary clause remains, a 2-SAT solution constructs a cover of size at most \(|D|+s\le2\nu(G)-l\). In the binary case failure is certified by a variable and its negation in the same strongly connected component of the implication graph. This certifies failure of that one-per-root recipe, not of the actual budgeted completion, which may purchase both options of one root and neither of another.

The first missing payment step is to turn the required singleton or pair witnesses, or the larger forbidden omission sets, into an improving exchange or an independently proved structural exclusion. Counting clauses alone does not give the bound.
