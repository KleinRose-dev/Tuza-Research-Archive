# Two private pages suffice outside canonical five-cliques

**Scope.** This chapter concerns the specified maximum-packing profile. A claim requiring a finite case table is conditional on the stated finite inputs, unless a replay is identified in the reproduction guide. No claim in this chapter is a premise for the unrestricted deductions of the manuscript.


All graphs here are finite and simple. Fix a maximum triangle packing \(P\), write \(F=E(P)\), and call its triangles roots. An external triangle is private to a root if it meets \(F\) on precisely one edge in that root. Otherwise it is crossing. An external triangle cannot use two edges of the same root. The private family of a root is empty, a book with one spine, or the three other faces of a \(K_4\) containing the root. For the last assertion, private pages on different edges must meet or they could replace their root and augment. Thus they have the same tip. All three spokes to the tip are already nonpacked, giving a private page on the third base as well. Any additional page on one of the bases could replace the root together with a page on another base.

Call the three-face case a clique root. Of the other roots, call those with zero or one private page short. Call a book with at least two private pages an ample book; call its common packed edge its spine. A canonical pair consists of roots \(vxa,vyb\), with all ten edges on \(v,x,a,y,b\) present, and private families exactly
\[
\{xay,xab\}\quad\text{and}\quad\{ybx,yba\}.
\]
Each root of such a pair determines its mate: its spine specifies \(xa\), its third root vertex specifies \(v\), and its two private tips specify \(y,b\). Hence the canonical pairs are disjoint as root pairs.

**Theorem.** For any fixed maximum \(P\), every crossing triangle either meets a short root, uses the spine of an ample book, or is wholly contained in the five-clique of a canonical pair. Let \(s\) be the number of short roots, \(p\) the number of canonical pairs, \(c\) the number of clique roots, and \(l\) the number of ample books outside those pairs. Then
\[
\tau(G)\le 2c+4p+l+3s=2\nu(G)+s-l .
\]
In particular any maximum packing without a short root is sufficient.

## Proof of the crossing assertion

Suppose \(U\) hits only clique roots and ample books and avoids the latter's spines. If \(U\) plus private replacements for all roots it hits can be packed, it increases the original packing. Each replacement is private, so legality against the untouched packing follows without another condition.

First suppose \(U=vxy\) hits two roots \(vxa,vyb\). Its only nonpacked edge is \(xy\). A book spine is \(va\) or \(xa\) on the first root and \(vb\) or \(yb\) on the second. When retaining only pages avoiding \(U\), the sole possible loss is the page using \(xy\) with spine \(xa\) or \(yb\), respectively. The surviving tips are outside \(\{v,x,y\}\). If both roots are cliques, use both faces omitting \(v\). Their cliques intersect only at \(v\) and possibly their common apex. To see this, a different root vertex in either clique would put the corresponding packed edge through \(v\) in the wrong private clique. The chosen faces avoid \(U\) and one another. If one root is a clique and the other a book, use the clique face omitting \(v\). The book spine has neither endpoint in this face, since any additional book root vertex in the clique would have put an edge of the book root there. Thus any surviving book page can be used.

For two books whose spines meet, they meet at \(v\). They lose no pages to \(U\); two pages conflict only when their tips agree, so two pages on either side are enough. For disjoint spines, conflict of surviving pages requires each tip to be the non-\(U\) endpoint of the other spine. This is at most one conflicting pair. Hence the only case with no possible selection has each book losing exactly one page and retaining a single page, with the two survivors conflicting. Loss of a page forces the spines to be \(xa,yb\); the two lost pages are \(xay,ybx\) and the two survivors are \(xab,yba\). The roots and these four pages give all edges of the indicated real \(K_5\). This is precisely a canonical pair.

Now suppose \(U\) hits three roots. All three edges of \(U\) are packed. Each root consists of one edge of \(U\) and its own distinct extra vertex. Each book spine joins one endpoint of that trace edge, its anchor, to its extra vertex. No private tip is a vertex of \(U\), as that would introduce an additional packed edge through the anchor. A private clique cannot contain another root's extra vertex, because it contains their shared \(U\)-vertex and would then contain another packed edge. Nor can it contain the third vertex of \(U\). Two private cliques consequently intersect only in their shared \(U\)-vertex and possibly a common apex.

- Three clique roots. Orient \(U\) cyclically and choose the private face omitting the tail of each root's trace edge. For each pair one omits the shared vertex, and every face avoids \(U\).
- Two clique roots. The book's anchor belongs to exactly one of the two clique roots. Omit the anchor in that clique and omit the shared vertex of the two cliques in the other clique. These faces are compatible, both avoid the book spine endpoints, and therefore avoid every private page on that spine.
- One clique root. Choose a private face omitting one of its two \(U\)-vertices. For a book, conflict is possible only if its anchor belongs to the chosen face, since its extra root vertex is outside the clique. At most one book can use the retained \(U\)-vertex as anchor. It loses at most one page: two blocked pages would have tips the extra root vertex and private apex of the clique, say \(a,t\), and would give the triangle \(bat\) where \(b\) is the book's extra vertex. Both \(ba,bt\) would be unoccupied book spokes and \(at\) an unoccupied private-clique spoke. This would be a triangle avoiding \(F\), impossible. Choose a surviving page of the possibly affected book. An unaffected book has at least two pages and any chosen page forbids at most one of them: for the same anchor only the same tip conflicts, and for distinct anchors only the mutual-extra-vertex pair can conflict.
- Three books. Restrict each to any two pages. If the anchors differ pairwise, each coupled pair of books forbids at most one of its four assignments. Among eight joint assignments, at most six are forbidden. If two share an anchor, their compatible pairs are at least two, by the matching condition on tips. The third anchor differs, as each vertex of \(U\) is in only two touched roots. For the third book to have no available choice, its two constraints with the first pair must forbid different choices, forcing at most one particular choice of that pair. Use another compatible pair and an available page of the third book.

In all four three-root cases the replacements and \(U\) would augment. This completes the crossing assertion.

## Actual covering payment

Take an opposite pair in each private \(K_4\), each unpaired ample spine, and all three root edges on each short root. For each canonical pair buy the four within-side edges of the partition \(\{v,x,a\}\mid\{y,b\}\) of its \(K_5\). This covers its whole five-clique and buys both spines \(xa,yb\). The crossing assertion proves coverage even when triangles in different local families share physical edges. Repeated purchases only reduce the cost. No assumption of edge-disjoint local supports is needed. ∎

The argument is analytic and independent of any finite root classification. It improves the threshold-five root payment: roots with at least three pages still pay one, roots with precisely two pay one or participate in a balanced pair, and a root with one or no page can cost three. In a strict counterexample every maximum packing therefore has \(s\ge l+1\) for these stronger classes. The proof does not guarantee the existence of a maximum packing with \(l\ge s\).
