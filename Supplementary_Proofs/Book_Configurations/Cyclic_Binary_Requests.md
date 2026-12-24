# A cyclic triple of pure binary requests cannot occur at an empty short

**Scope.** This chapter concerns the specified maximum-packing profile. A claim requiring a finite case table is conditional on the stated finite inputs, unless a replay is identified in the reproduction guide. No claim in this chapter is a premise for the unrestricted deductions of the manuscript.


Use a maximum packing and the private-book terminology of the two-page theorem. A binary request on a short-root edge uses just one other packed edge. It is pure here if that edge is in an unpaired ample book and is not its spine. Its anchor is the common vertex of the two packed edges.

**Theorem.** Let \(a_0a_1a_2\) be an empty short root. There do not exist three pure binary requests \(a_i a_{i+1}x_i\), indices modulo \(3\), anchored at \(a_i\), one on each short-root edge. The reverse cyclic order is equally forbidden.

**Analytic reduction.** The three book roots are distinct, since each meets the short in just one vertex and they meet it at different vertices. Every \(x_i\) is outside the short. If adjacent \(x_i,x_{i+1}\) coincide, the shared nonshort side \(a_{i+1}x_i\) is free in one request and packed in the next. Thus the \(x_i\) are distinct. Write the book roots as \(a_i x_i p_i\). No \(p_i\) lies in the short or equals \(x_i\), and \(p_i\ne x_{i-1}\) because \(a_i x_{i-1}\) is unoccupied. The spine of book \(i\) is \(a_i p_i\) or \(x_i p_i\).

The requests are pairwise edge-disjoint. A page is blocked by them exactly when it uses one of their free sides \(a_{j+1}x_j\). For spine \(a_i p_i\) any private tip in the short would add a second packed edge, so only the page at \(x_{i-1}\) can be blocked. For spine \(x_i p_i\), a blocked page has either tip \(a_{i+1}\) and uses \(x_i a_{i+1}\), or \(p_i=x_{i+1}\) and tip \(a_{i+2}\), using the next request's free side. In the latter case the former page is not private, because \(p_i a_{i+1}=x_{i+1}a_{i+1}\) is packed. Thus at most one page is blocked in every book, and each book has a surviving page. If two pages in different books survive and are compatible, pack those two pages together with the three requests, replacing the four touched roots by five triangles. All private pages and all request traces avoid the untouched roots.

What remains is the case where every cross-book pair of surviving pages conflicts. In each book keep one surviving page and any distinct second page. Take the graph consisting only of the four roots, three requests and the six retained pages. All edges of this graph are either edges of one of the four roots or are expressly unoccupied in the original packing. So the trace of every triangle in the small graph is exact in the original graph. An unoccupied triangle contradicts maximality. A private page of the short contradicts emptiness. A private page off a book spine contradicts its private-book description.

**Complete finite check.** Label the \(a_i\) by \(0,1,2\) and the \(x_i\) by \(3,4,5\), respectively. Each \(p_i\) is the next \(x_{i+1}\) or a label in \(\{6,7,8\}\). Repeated extra vertices receive repeated labels. Give the six retained page tips their old labels if already named and otherwise use \(\{9,\ldots,14\}\), repeating a label for identical tips. Thus fifteen labels suffice. In the checker unused labels are harmless, and a tip using an unused label from \(\{6,7,8\}\) merely provides another representation.

The enumerator tries every such \(p_i\) triple and both spine choices per book. It keeps exactly the assignments in which the four roots are edge-disjoint and the three request sides declared free really are free. It scans all labelled tips for a surviving private first page and a distinct private second page per spine. It retains the assignments where every surviving pair from different books conflicts. Therefore an obstruction would appear in the domain, up to our permitted labelling. The certificate specifies a forbidden actual triangle for each of the 90 labelled assignments in this domain. The checker reconstructs the edge set and checks the witness trace, and also verifies that the certificate contains exactly one row for every generated input.

Replay from the workspace root with


Certificate · Enumerator and checker

## Consequence for the general unit-deficit search

Suppose every short edge at an empty short has a pure binary request and at most three distinct unpaired books provide edges of these requests. Orient each short edge towards its request anchor. Every choice of one such request per edge gives a transitive orientation, by the theorem. In fact some corner has both incident directions forced outward, regardless of the choice.

To see the last assertion, two distinct edges must be fixed in opposite senses relative to the clockwise cyclic orientation. Otherwise one of the two cycles would be obtainable. Three fixed edges give a transitive orientation and hence a fixed source. With two fixed edges and a reversible third, the fixed ones converge to a sink or diverge from a source. Only convergence needs exclusion. Say \(ha,hb\) are fixed toward \(h\), while the request on \(ab\) can be anchored at \(a\) or at \(b\). The binary fan lemma applied at \(b\) yields requests \(hbz,abz\) with the same tip, anchored at \(h,a\). Applied at \(a\) it yields \(haw,abw\) anchored at \(h,b\). Necessarily \(w\ne z\), since a single request on \(ab\) cannot be binary with both nonshort sides packed.

The two requests \(hbz,haw\) are edge-disjoint and cannot use the same unpaired book. Otherwise that book has root \(hzw\) and spine \(zw\). If it has a page avoiding both requests, that page with the two requests replaces the short and the book root by three triangles. If it has no such page, both its pages have tips \(a,b\), the only tips that can conflict. The two pages give free \(az,bz,aw,bw\), making \(abz\) and \(abw\) private to the short, a contradiction. So \(h\) uses two distinct books, and \(a,b\) each use another distinct book, since no book root meets two short vertices. This contradicts the bound of three.

At the fixed source, all pure binary requests across the two incident edges therefore point toward the other two vertices. Each pair uses distinct books, so the binary fan lemma makes their tips equal. In particular each of the two edges has just one such request. The common tip is a real intersection vertex of the two witnessing books, and its edge to the source pays both requests. There can still be other three-trace requests.
