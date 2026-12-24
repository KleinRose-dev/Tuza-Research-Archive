# Four books without a common vertex, with only two-book shorts

**Scope.** This chapter concerns the specified maximum-packing profile. A claim requiring a finite case table is conditional on the stated finite inputs, unless a replay is identified in the reproduction guide. No claim in this chapter is a premise for the unrestricted deductions of the manuscript.


**Theorem.** Suppose a maximum packing has four unpaired ample books and five short roots, each short meeting exactly two unpaired books. If the four book roots have no common vertex, the graph satisfies Tuza's inequality.

Suppose it is strict. The repeated-interface repair ensures that its five shorts correspond to five distinct book pairs. The incidence reduction then shows that there is a vertex \(x\) of three book roots and a fourth book root meeting two of these books at distinct vertices \(u,v\) other than \(x\). Relabel the roots as
\[
xua,\quad xvb,\quad xcC,\quad uvd .
\]
The first, second and fourth roots each have just one vertex not in another book, namely \(a,b,d\). Each short meeting two books meets each in a private vertex, because it meets the other book at a different vertex and meets no third book. Thus the five shorts have the form
\[
abp,\quad acq,\quad bc'r,\quad ads,\quad bdt,
\qquad c'\in\{c,C\}.
\]
The exterior tips \(p,q,r,s,t\) lie outside all four books, and may coincide only when the specified shorts remain edge-disjoint.

At each such exterior vertex the two pure requests on its incident short edges are binary and have the common tip of its two books, by the binary fan lemma. Thus \(xp,xq,xr,us,vt\) are free edges. Moreover these requests force \(xa,ua\) to be nonspines in the first book, \(xb,vb\) in the second, and \(ud,vd\) in the fourth. The spines of those books are \(xu,xv,uv\) respectively. In the third book, \(xc\) is a nonspine, and so is \(xc'\). Hence its spine is \(cC\) or \(xC\) when \(c'=c\), and \(cC\) when \(c'=C\).

We keep only the nine roots, the five specified free fan edges, and any two private pages of each of the four books. Every edge of the resulting local graph has its exact trace known in the original graph: it is packed in one of those nine roots or else expressly free. A ten-triangle packing in this local graph gives an augmentation irrespective of all untouched roots.

The finite support is as follows. Label \(x,u,v,a,b,c,C,d\) by \(0,\ldots,7\). Introduce the exterior labels for \(p,q,r,s,t\) in first-occurrence order, starting at \(8\). There are three choices of \(c'\) and third spine listed above. For these choices and every exterior labelling, discard only a repeated occupied edge or a declared free edge that is packed. Choose the two retained private tips for each spine in book order, reusing named vertices and introducing consecutive labels for previously unnamed vertices. A pair of distinct new labels can be introduced in increasing order, since they were indistinguishable before the current pair. The upper bound is \(8+5+8=21\) vertices. Retained pages are required to use exactly their own spines among the nine roots.

An input can be refuted as soon as it contains a triangle that is unoccupied, private off a specified spine, or crossing between unpaired books and avoiding all spines without using any short edge. The last exclusion follows from the two-page crossing theorem, since the unpaired books do not form canonical pairs. These exclusions use actual triangles of the input. When testing partial page choices they remain valid for every extension, since the root traces are fixed from the start.

The finite verifier constructs and checks a ten-triangle packing for every remaining input. First it looks for six compatible core triangles with one chosen page from each book. When that restriction fails, it searches all actual triangles of the prescribed support. The output check counts ten triangles, checks the exact size of their edge union, and checks that every used edge belongs to the prescribed graph. The first search indexes six-triangle packings; it imposes no restriction on augmentations found by the second. The command to reconstruct all witnesses and check them is


The replay has 13 core layouts after rejecting those with a forbidden triangle, and 322,131 rejected page-choice prefixes. It verifies 449,615 ten-triangle packings using six core triangles and four pages, and 45,988 other ten-triangle packings. Thus every one of the 495,603 remaining full templates augments.

This excludes the noncommon-vertex arrangement of the all-two-book-short case for \(l=4,s=5\). It does not resolve four-book cases with a common vertex, or with a short meeting more than two unpaired books.
