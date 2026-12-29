# A stronger comparison of the first two thresholds

**elcontemplador · 29 December 2026**

Put $F_r(n)=e(n,r)-1$, the maximum number of edges in a simple $n$-vertex graph with between one and $r-1$ triangles at every edge. Each such triangle is a page of that edge. For [Erdős #600](https://erdosproblemaday.com/problem/600), for all $n\ge7$ we have

$$
 \boxed{F_3(n)\le\frac{17}{9}F_2(n)},\qquad
 e(n,3)\le\frac{17}{9} e(n,2)-\frac89.
$$

This strengthens the factor $99/50$ in [REWIRE](REWIRE.md). We improve the deletion bound outside three types of blocks, then use new edges to deal with all three. Two of the types are closed under the relevant deletions in the sense that they cannot newly arise. The third can appear, so we arrange to handle it **after** deleting vertices. Both fixed-parameter limits remain open.

## 1. Strong deletion outside three types of blocks

In a graph with one or two triangles per edge, form the graph $T$ of triangles, joining two when they share an edge. Its components partition the original edges into blocks. Every triangle is internal to one block. Write $M$ for the number of edges and $D$ for the number in just one triangle. Then $D$ is the degree deficiency of $T$ from three and $2M=3|V(T)|+D$. By [TWO, §§1–2](TWO.md#1-the-graph-of-triangles), the maximum number of edges one can keep with exactly one triangle at every retained edge is $3f(T)$, where $f$ is the maximum size of an independent set containing no entire degree-three neighborhood.

To see this correspondence, the selected triangles must be edge-disjoint. Any accidental triangle among their edges would have three selected neighbors in $T$, one for each of its edges. Conversely such a triple of neighbors would create an accidental triangle. Also $T$ in a block outside $K_4$ is triangle-free. If $abc$ and $abp$ had a common neighbor it would have to be $acp$ or $bcp$, forcing a whole tetrahedron.

Call $K_4$ and the octahedron $K_{2,2,2}$ **special**. Let $J$ be the octahedron with one edge missing. The best guaranteed numbers of edges we will use in each block are the following, with counts local to that block.

| Block | Retention |
|---|---:|
| Special | exactly $M/2$ |
| $J$ | exactly $6$ out of $11$ |
| All others | at least $\max(4M/7,M/2+D/8)$ |

Consequently $6/11$ is the optimal guaranteed retention fraction outside special blocks. For nonempty graphs with no special blocks equality requires and suffices that every block is $J$.

**Proof.** In $K_4$ keep one triangle. For the octahedron the graph $T$ is the cube (choose one vertex from each part). Neither graph allows a further choice beyond the stated half, by [TWO, §2](TWO.md#2-strong-retention) or the exceptional cases of the cubic theorem. For $J$, the graph of triangles is the cube minus two adjacent vertices, that is, $K_{3,3}$ minus two disjoint edges. An independent triple has to be a whole part, and each part is the neighborhood of a degree-three vertex. Two vertices in a part work, so six edges is exact.

The factor $4/7$ in the last row is optimal too. Glue two copies of $J$ along a one-page edge in each, with no further identifications. There is no triangle using vertices exclusive to opposite sides. The common edge now has two pages. This single block has $21$ edges and its graph of triangles is the [twelve-vertex equality graph](https://github.com/elcontemplador/regular-graph-covers/blob/753bcd721c57c087fc64ac281c83abee2e65e742/BOUNDARY.md#1-statement) made from two copies of $K_{3,3}$ minus two disjoint edges joined by a bridge. Thus exactly twelve edges can be retained. Equivalently, each half allows just two selected triangles, and two per side are possible by avoiding the bridge endpoints.

In a nonspecial block $T$ is triangle-free. For the $4M/7$ estimate apply the [degree-weighted subcubic theorem](https://github.com/elcontemplador/regular-graph-covers/blob/753bcd721c57c087fc64ac281c83abee2e65e742/BOUNDARY.md), which gives $21f(T)\ge 6|V(T)|+2D=4M$ with a short list of possible exceptions. We rule these out apart from $J$.

* The cases $K_3,K_4$ are excluded by triangle-freeness. A cubic component on eight triangles would give a block of twelve edges all with two pages. All nonisolated vertices in that block have degree at least four, since their neighbors induce a two-regular triangle-free graph. There are at most six such vertices, and at least six for twelve edges. All degrees are four, giving the octahedron.
* $D=1,2$ are impossible. The one-page edges form an even-degree subgraph, by summing the triangles modulo two. The row with nine triangles and $D=5$ cannot fail the bound for a triangle-free $T$.
* It remains to consider six triangles and $D=4$, so $M=11$. We need only consider minimum degree at least two in $T$. The four one-page edges form a four-cycle. Each of its vertices has degree at least three in the block. Otherwise a triangle would have two one-page edges, giving degree at most one in $T$. Each other nonisolated vertex has degree at least four by the same neighborhood argument as above. The degree sum $22$ gives at most six vertices, and eleven edges require six. No vertex is universal, since its five neighbors would induce six edges with maximum degree at most two. The degree sequence is $4,4,4,4,3,3$. The complement is either a path on four vertices and an edge, or two three-vertex paths. The latter would give a $K_4$ on the four leaves. The former gives exactly $J$.

For $M/2+D/8$, in a noncycle component take an admissible set of degree deficiency at least $D/2$ by [TWO, §2.1](TWO.md#21-low-degrees), and extend it maximally. For its final size $a$, [the maximality count in TWO, §2.4](TWO.md#24-maximal-extension-and-count) gives $4a\ge |V(T)|+D/2$, which suffices. For a cycle on $t\ge4$ vertices, $D=t$, $M=2t$ and $3\lfloor t/2\rfloor\ge M/2+D/8$. The block $J$ attains this bound as well.

Here are details of this last count to make the application independent of the earlier stability calculation. In a noncycle component let $U$ consist of the vertices of degree below three. Among them avoid adjacent pairs and the triples that are whole neighborhoods of degree-three vertices. Each member of $U$ lies in at most two of these constraints, one per neighbor. Replace each triple by just one of its pairs, chosen to minimize the number of cycles in the resulting simple graph on $U$. An all-original cycle would be a whole component of $T$, excluded. An edge $ij$ of a cycle supplied by a triple $ijk$ has no second supplier, since $i,j$ each already use both constraints on the cycle. Vertex $k$ has degree at most one since that triple missed it. Changing $ij$ to $ik$ breaks the cycle and joins the resulting path to a different component, a contradiction.

Thus the pair graph is bipartite. Taking a heavier side with weights $3-d_T(v)$ gives the required admissible set. After extending it maximally, let $n_i$ count outside vertices with $i$ selected neighbors for $0\le i\le2$. Each vertex counted by $n_0$ would be addable unless it were the third neighbor of a degree-three vertex counted by $n_2$. Each such witness works for only one vertex. Hence $n_0\le n_2$ and $|V(T)|\le a+n_1+2n_2\le4a-D/2$ by counting the incident edges. This is the degree-weighted version of the cubic count in [Cabrera-Martínez, Theorem 2.2](https://www.pmf.ni.ac.rs/filomat-content/2024/38-18/38-18-21-22517.pdf#page=2). $\square$

## 2. Reservations

We use the [construction from REWIRE, §1](REWIRE.md#1-the-construction). Take disjoint vertex sets $X,Y$ of the same size, with a bijection $v\mapsto x_v$ from the pivots $Y$ to the new apices $X$. First remove $X$ and drop edges left without a triangle. This last operation destroys no triangle. Keep the original special blocks separate for the rules in Section 3. No new special block can appear in the rest. A tetrahedron or octahedron was already a whole block, since each of its edges has two pages inside it.

The following rule works in any intact special block and in any $J$ block, including one newly formed by removal and cleaning. If the block meets $Y$, choose any **one** pivot $v$ there. Pick an edge $ab$ between neighbors of $v$ in that block, take an optimum avoiding $a$, then put back $ab$. Use $x_v$ as apex over $ab$, gaining three edges over the optimum.

In a special block the optimum can avoid any specified vertex. In the octahedron take its opposite vertex as apex over two disjoint edges on the remaining four vertices. To check the rule in $J$, label the parts $01,23,45$, with $02$ absent. An optimum avoids any one of $0,2,4,5$. For example, take $124,135$ to avoid $0$ and $035,125$ to avoid $4$. The other cases follow by symmetry. For $v=0,3$ use the triangle $034$, for $v=1,2$ use $124$, in both cases taking $a=4$. For $v=4,5$ use $03v$ and $a=0$.

All ordinary retained edges and restored pairs lie in the cleaned graph. A restored pair has no triangle there among the retained and restored edges, since $a$ was isolated in its block and no triangle crosses blocks. The sets of neighbors of a fixed pivot from distinct blocks are disjoint with no edges between them, since otherwise a triangle would cross blocks. Thus each apex sees precisely an induced matching on its reserved pairs. The apices are independent. Every final edge therefore has exactly one page.

## 3. Random sets and special blocks

Assume $n\ge18$. Put $p=1/36$. Randomize $k$ between $\lfloor np\rfloor,\lceil np\rceil$ with mean $np$. Conditional on $k$, choose uniform disjoint $k$-sets $X,Y$. For two given distinct vertices the probability that both belong to $X$ (likewise both to $Y$) is
$$
 b=\frac{\mathbb E[k(k-1)]}{n(n-1)}
 \le p^2-\frac{p(1-p)-1/(4n)}{n-1},
$$
using $\operatorname{Var} k\le1/4$. The probability that the first belongs to $X$ and the second to $Y$ is $b+p/(n-1)$.

Take half the edges in each original special block meeting $X$ in at most one vertex, avoiding that vertex if present. Apply Section 2 whenever there is no hit by $X$ but at least one hit by $Y$. With at least two hits by $X$ discard the block, except that in an octahedron with exactly two **adjacent** hits take a triangle on the remaining four vertices.

In a block with $\ell$ vertices and $m$ edges, the probability of a reservation is at least
$$
 \ell p-\binom{\ell}{2} b-\ell(\ell-1)\left(b+\frac{p}{n-1}\right).
$$
Use the first two inclusion-exclusion terms for a hit by $Y$, then a union bound for simultaneous hits by $X,Y$. The relative gain per reservation is $3/m$.

Charge any loss below half a block to pairs in $X$, in units of the block's edge count. In a tetrahedron charge $1/2$ per pair. In an octahedron charge $1/4$ per adjacent pair and $1/2$ per opposite pair. With exactly two hits this suffices by construction, and with three or more hits even three charges of $1/4$ suffice. Expected relative losses are at most $3b$ and $(9/2)b$, respectively.

Therefore the expected increments over half, relative to block size, are bounded below by
$$
 2p-12b-\frac{6p}{n-1},\qquad
 \frac32 p-\frac{63}{4}b-\frac{15p}{2(n-1)}
$$
respectively. The first dominates the second. For $18\le n\le36$ we have $b=0$, so the second is at least $1/34$. For $n>36$, use the variance bound above and
$$
 \frac{63}{4}\left(p(1-p)-\frac1{4n}\right)\ge\frac{15p}{2}.
$$
The second is then at least $3p/2-63p^2/4=17/576>1/34$. This proves expected retention at least $1/2+1/34=9/17$ on all original special blocks.

## 4. The other blocks

Only for $18\le n<36$, set aside all original $J$ blocks and use the following direct treatment on them. At most one vertex is deleted. Take six edges if possible, otherwise three. With the labels of Section 2 the only possible losses are when $1$ or $3$ is deleted, and a triangle still remains in either case. Hence their expected retention fraction is at least
$$
 (6-6p)/11=35/66>9/17.
$$

Write $S,D$ for the number of edges and the number of one-page edges in the remaining original nonspecial blocks and $S',D'$ for the corresponding counts after removal and cleaning. We claim that conditional on $k,X$, our expected output on this part, counting reservations, can reach at least
$$
 \frac{55}{98} S'+\frac{1}{56}D'. \tag{1}
$$
In every cleaned block other than $J$, Section 1 gives this directly, by mixing the two bounds with weights $6/7,1/7$.

A $J$ block needs $6+12/49$ edges in (1). When $k=0$ there is no such block because the only orders allowing $k=0$ had the original ones set aside. When $k\ge1$ put $q=k/(n-k)$. Then
$$
 \frac{1}{70}\le q\le\frac{1}{17}.
$$
Indeed $n\le36(k+1)-1$ and $n\ge18k$, the latter by $n\ge18$ if $k=1$ and $n\ge36(k-1)+1$ otherwise. Conditional on $k,X$, the probability that the block meets $Y$ is at least
$$
 6q-15q^2\ge6/70-15/70^2>4/49.
$$
This uses the first two inclusion-exclusion terms for sampling without replacement. Section 2 adds three edges on a hit, enough for (1).

The chance an edge loses an endpoint is $2p-b$. If a two-page edge survives its endpoints, it can also be lost by removal of both page vertices, an event of unconditional probability $b$. For a one-page edge use $p$ instead. Every original one-page edge keeps its unique page if all three vertices of its triangle survive. Thus
$$
 \mathbb E S'\ge (1-2p)S-pD,\qquad
 \mathbb E D'\ge (1-3p)D.
$$
Here a one-page edge means an edge in exactly one triangle, regardless of the other edges of that triangle. Taking expectations in (1), the coefficient of $D$ is
$$
 (1-3p)/56-55p/98>0,
$$
and that of $S$ is $55(1-2p)/98=935/1764>9/17$. This proves the claimed comparison by summing expectations, since some output achieves at least the mean.

## 5. Orders seven through seventeen

Write $M=F_3(n)$. On any edge the endpoint degrees sum to at most $n+2$, since there are at most two common neighbors. Summing and applying Cauchy-Schwarz gives $4M^2/n\le(n+2)M$. The following lower bounds on $F_2(n)$ all exceed $9n(n+2)/68$ at the indicated orders.

| $n$ | 7 | 8 | 9–10 | 11 | 12 | 13 | 14 | 15–17 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Edges | 9 | 12 | 18 | 21 | 24 | 30 | 36 | 45 |

At seven use three triangles sharing just one vertex. At nine take a three-by-three grid with each row and column a triangle. Delete one point and its two triangles for eight. Isolated vertices extend examples to larger orders.

At fifteen use the standard graph on the fifteen two-element subsets of a six-element set, adjacent when disjoint. Every edge lies in just one triangle, a partition into pairs. Each point belongs to three triangles. Delete points, keeping just the triangles that survive intact. For fourteen remove one point, for thirteen two adjacent points, and for twelve all three points of one triangle. These remove three, five and seven triangles, respectively. For eleven remove the four points $12,34,15,36$ (digits name elements of a pair). Consecutive pairs in this cyclic list are disjoint and opposite pairs intersect. Thus exactly $4\cdot3-4=8$ triangles are lost. This proves the table and completes the proof. $\square$
