# Full private cliques and long private books

**Scope.** This chapter concerns the specified maximum-packing profile. A claim requiring a finite case table is conditional on the stated finite inputs, unless a replay is identified in the reproduction guide. No claim in this chapter is a premise for the unrestricted deductions of the manuscript.


Fix a maximum triangle packing \(P\) of a finite simple graph \(G\). A page private to \(T\in P\) is a triangle outside \(P\) meeting \(E(P)\) in exactly one edge, and that edge belongs to \(T\).

**Private-clique lemma.** If private pages of \(T\) occur on two different bases, then precisely the three faces outside \(T\) of a single real \(K_4\) are private to \(T\). In particular exactly two active private bases are impossible.

Write \(T=abc\), and take pages \(abx,acy\). Without a common tip they could replace \(T\) and increase rank, so \(x=y\) for every choice on these two bases. All three spokes \(ax,bx,cx\) in these pages are outside \(E(P)\). The third face \(bcx\) therefore meets \(E(P)\) only in \(bc\). Pairing it with either other base shows uniqueness as well. Call such a root a *clique root*. Every other root has all its private pages on at most one base; call it a *book root*, allowing an empty book. A long book has at least five private pages outside \(P\), and a short book has at most four. Write \(c,l,s\) for the numbers of clique, long-book and short-book roots.

**Theorem.** Every triangle with edges in two or three different packed roots either uses the spine of a long book or meets a short-book root. Consequently
\[
\tau(G)\le 2c+l+3s=2\nu(G)+s-l.
\]
In particular the bound is at most \(2\nu(G)\) whenever some maximum packing has \(l\ge s\).

**Proof.** Each clique root \(T\) has its private clique \(D_T\). This clique contains no edge of another packed root: any edge outside \(T\) belongs to its private faces and such faces use only their own base from \(E(P)\). Two clique roots touched by the same crossing triangle \(U\) share a vertex \(v\) where their two trace edges meet. Their private cliques can share \(v\) and possibly a common private tip. No other original root vertex can be common to them, as it would produce an edge from the corresponding root to \(v\) in the other's private clique.

Let \(r\in\{2,3\}\) be the number of roots hit by \(U\), each on one edge. Choose disjoint replacement faces for its clique roots, as follows. For one clique root, omit an endpoint of its trace edge. For two, omit their common vertex in both of their cliques. For three, orient the three edges of \(U\) cyclically and in each clique omit the tail of its trace edge. For every pair in the last case one face omits the common endpoint, so a shared private tip cannot produce conflict. In all cases the chosen faces are private and avoid \(U\): the only edge of \(U\) in a given private clique is its root trace edge, since another edge there would put all three vertices of \(U\) in that clique, including another root's trace edge.

Suppose now that no short-book root is hit and \(U\) avoids the spines of all long books. Replace each of the remaining long-book roots hit by \(U\) by one of its private pages, greedily. Its own spine is avoided by \(U\) and by every previously chosen private face of a different root. A non-spine edge hits at most one page of this book. There are \(3-r\) nonpacked edges of \(U\), and each previously chosen face has just two nonpacked edges. At most
\[
(3-r)+2(r-1)=r+1\le4
\]
of the pages can be blocked. Every long book has at least five pages, so a replacement exists. Appending \(U\) to the \(r\) replacements increases the original packing, since all replacements are private and \(U\) hits no retained root. This contradiction proves the trace statement.

Buy an opposite pair in each clique root's private \(K_4\), one spine per long book, and all three root edges of every short book. This hits roots and private pages. Each crossing triangle is hit by the trace statement. Every triangle meets \(E(P)\), since \(P\) is maximum, which completes the proof. ∎

In an edge-minimal strict counterexample this gives \(s\ge l+1\) for every maximum packing. It does not prove that a packing with \(l\ge s\) must exist. For example each maximum packing of \(K_5\) has two short-book roots and no long book, although its cover number is four. The next issue on this route is to cover the interactions meeting short-book roots while using the unused budget on the long-book side. This is a concrete remaining payment problem, not a consequence of the counting lemma.

This argument uses the private-page geometry of graph triangles and only asks for simultaneous replacements on the at most three roots of a single triangle. Related book-cover methods use hypotheses about simultaneous selections from prescribed books. [Wang, Lemma 2.2](https://sichenwang.com/publications/tuza-conjecture/paper.pdf).
