# Private pages at a packing root

**PROVED for arbitrary finite simple graphs and maximum packings.**
Let \(T=abc\) belong to the component \(\mathcal Q\), \(F=E(\mathcal Q)\), and call \(U\) a private page on \(e\) when \(E(U)\cap F=\{e\}\). A private page avoids every packed root other than \(T\): it avoids the other roots of \(\mathcal Q\) by definition, and it cannot meet an edge from another component because a triangle's edges pairwise intersect at vertices.

Suppose \(ab\) and \(ac\) each have a private page. Write arbitrary pages \(abx\) and \(acy\). Their tips are outside \(T\), since neither page is \(T\). Unless \(x=y\), the pages have disjoint edge sets and would replace \(T\) by two triangles. Thus every choice of the two tips agrees. Each group is a singleton with the same tip \(x\), and \(abcx\) is a real \(K_4\). A private page on \(bc\), if present, must also have tip \(x\) by applying the same argument to \(ab,bc\). 

This gives the complete private-trace classification:

| Active private bases on a root | Possible private pages |
|---|---|
| None | No private constraint |
| One base | A book of arbitrary multiplicity on that base |
| Two bases | Exactly the two pages at one common tip in a real \(K_4\) |
| Three bases | Exactly the three external faces of a real \(K_4\) at one common tip |

A common tip may be a different core vertex rather than an outside vertex. The other mandatory restrictions on these cases come from all affected triangles and real packing augmentation. The finite proof checks them by building the entire compressed graph, including unaffected triangles needed to detect failure of maximality. In particular three disjoint affected triangles contradict the hypothesis in the two-root case, regardless of how their traces split among the roots.

An edge of \(E(T)\) with a private page is compulsory only under the one-omission-per-root strategy with purchases inside \(F\). In an unrestricted cover, one can pay a spoke of that private page. When a spine has at least five private pages with distinct tips, it is compulsory for a four-edge cover, since their spoke pairs are disjoint. The multiplicity lemma uses the exact cost of such alternate spoke payments and also handles a tip shared by several base constraints.

For a singleton component this classification immediately supplies a two-edge cover, without a finite check. Buy two root edges if at most two have private pages. If all three have private pages then all affected triangles are precisely the \(K_4\) faces; buy a pair of opposite edges. This also proves \(\lambda\le2\) for singleton components containing a \(K_4\).
