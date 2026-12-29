# Two pages, equality and stability

**elcontemplador · 29 December 2026**

Use the [deletion definitions](PROOF.md#1-statements) at $r=2$. Then
$$
 \rho_2=\tfrac12,\qquad \sigma_2=\tfrac13.
$$
We characterize all equality cases, with quantitative improvements away from them. For the extremal numbers this implies
$$
 F_3(n)\le2F_2(n),\qquad e(n,3)\le2e(n,2)-1.
$$
For $n\ge3$ equality holds precisely at $n=4,6$. A [further comparison](REWIRE.md) allows new edges on the same vertex set to get a uniform improvement on the factor two for large $n$. The fixed-parameter limits remain open.

## 1. The graph of triangles

Let every edge of $G$ belong to one or two triangles. Let $T$ be the graph with these triangles as vertices, adjacent when they share an edge. It has maximum degree at most three. Write $t=|V(T)|$, $b=|E(T)|$, $M=|E(G)|$. Then
$$
 M=3t-b,\qquad D=\sum_{v\in V(T)}(3-d_T(v))=3t-2b,\qquad
 M= (3t+D)/2.
$$
Indeed each shared edge gives one edge in $T$, and two distinct triangles share at most one edge.

The components of $T$ partition the edges of $G$ into **blocks**. Every triangle lies in one block, and all pages of each edge lie there. Edge deletion can be treated separately in each block. Blocks are allowed to meet in vertices.

A copy of $K_4$ or of the octahedron $K_{2,2,2}$ is a whole block. All its edges already have two pages, and its graph of triangles is connected, respectively $K_4$ or the cube $Q_3$ (choose one vertex of each part). In any other block $T$ is triangle-free. Indeed if triangles $abc,abp$ have a common neighbor in $T$, that neighbor cannot use $ab$ and has to be $acp$ or $bcp$, forcing a $K_4$.

The following estimates refer to the **retained** edge counts. Write $M_s$ for the number of edges outside the $K_4$ and octahedron blocks and $M_w$ for the number outside the $K_4$ blocks.
$$
 \begin{array}{c|c|c}
 &\text{guaranteed retention}&\text{equality at the baseline}\\ \hline
 \text{strong}& M/2+M_s/100&M_s=0\\
 \text{weak}& 2M/3+M_w/138&M_w=0
 \end{array}
$$
In the last column the baseline is $M/2$ or $2M/3$, respectively. The improvement constants are not claimed optimal.

Here are two useful local facts outside the $K_4$ blocks. If a degree-three vertex $u=abc$ of $T$ has neighbors
$$
 x=abp,\qquad y=acq,\qquad w=bcr,
$$
the vertices $p,q,r$ are distinct and outside $abc$, since any coincidence gives a $K_4$. The neighbors $x,y,w$ are independent in $T$. If $p,q,r$ are pairwise adjacent in $G$, the six vertices contain the octahedron with opposite pairs $(a,r),(b,q),(c,p)$. By saturation it is the entire block. In particular outside both exceptional types at least one of $pq,pr,qr$ is absent.

## 2. Strong retention

Call $A\subseteq V(T)$ admissible if it is independent and contains no entire neighborhood of a degree-three vertex. The edges of the triangles of $A$ give a valid strong output with $3|A|$ edges. In fact they are disjoint as edge sets, and a further triangle made from their edges would have three different neighbors in $A$, one for each of its edges. This would give a forbidden neighborhood. Conversely the triangles of a valid strong output form an admissible set, and their union is the output.

A $K_4$ block allows exactly one chosen triangle, retaining three out of six edges. In a cube every independent triple lies in a parity class. Indeed a pair of different parities that is nonadjacent must be antipodal, and such a pair cannot be extended. Each triple in a parity class is a whole neighborhood, since the antipode of its fourth member sees exactly those three. Thus the maximum admissible size is two, retaining six of twelve octahedron edges. Moreover, in either type of block the optimum can avoid any specified vertex of $G$. In the octahedron take the opposite vertex as apex over two disjoint edges on the remaining four vertices.

We work in one other block, using $M,t,D$ locally. If $T$ is a cycle, its length is at least four. An ordinary maximum independent set retains $3\lfloor t/2\rfloor\ge (3/5)M$ since $M=2t$. Assume henceforth that the component is not a cycle.

### 2.1. Low degrees

Put $U=\{v:d_T(v)<3\}$. An admissible set inside $U$ is constrained by edges of $T[U]$ and triples $N_T(v)\subseteq U$ with $d_T(v)=3$. Each $u\in U$ belongs to at most $d_T(u)\le2$ constraints. Its neighbors in $U$ give the pair constraints, and only its neighbors outside $U$ can give triple constraints.

Replace each triple by just one of its pairs. Among these choices minimize the number of cycles in the resulting simple graph $J$ on $U$, which has maximum degree at most two. A cycle using only original edges would be an entire component of $T$ since all vertices are in $U$. Any other cycle contains an edge $ij$ chosen from some triple $ijk$. Both $i$ and $j$ already use their two constraints on the cycle, so there is no other constraint supplying $ij$. Also $k$ has degree at most one in $J$ since this constraint missed it. Changing $ij$ to $ik$ breaks the cycle and joins the resulting path to a different component, creating no cycle. This contradicts minimality.

Thus $J$ is bipartite. One side is an admissible subset $A_0$ of $U$ with weight at least $D/2$, using weights $3-d_T(v)$. This includes the case $U=\varnothing$.

### 2.2. A small choice around a center

At any vertex $u$ of $T$ at distance at least two from $U$, use the notation of §1, relabeling so that $pr$ is missing. All three neighbors have degree three. Let $z=brg$ be the other triangle on $br$ besides $w=bcr$. Here $g\ne c,p,a$, by distinctness from $w$, absence of $pr$, and exclusion of $K_4$ on $a,b,c,r$, respectively. Also $g\ne q$ because $bq$ would force a $K_4$ on $a,b,c,q$. Consequently $x,y,z$ are independent in $T$, and $y$ and $z$ are vertex-disjoint in $G$. No triangle can share an edge with each of two vertex-disjoint triangles. Thus $\{x,y,z\}$ is admissible.

This choice selects two neighbors of $u$ and one vertex at distance two, called its far vertex. The third neighbor $w$ already has a selected neighbor $z$. Interchanging $a,c$ and $p,r$ gives a second choice with a different far vertex, the other triangle on $bp$. Indeed no triangle uses both $bp$ and $br$. These are the only two choices we will need at each eligible vertex.

### 2.3. Packing the choices

Use a bipartition from §2.1 putting all isolated vertices of $J$ on the chosen side (moving them there if necessary). Write $d$ for the weight of $A_0$, so $d\ge D/2$ and $|A_0|\le d$. Every vertex of $U$ is within distance two of $A_0$ in $T$, since adjacent vertices in $J$ are at distance at most two in $T$.

Take a maximal collection of $P$ centers at distance at least two from $U$ and at mutual distances at least four, each equipped with one of its two choices from §2.2. Require the chosen triples and $A_0$ to be pairwise disjoint with admissible union $S$. Maximal here means we cannot add one more equipped center, leaving the previous choices unchanged. Use infinite distance to the empty set. We claim
$$
 t\le15d+50P .
 \tag{1}
$$

Count endpoints of the following walks in $T$ **with repetitions**, always starting at the indicated root and never immediately reversing an edge.

* From each member of $A_0$ use every walk of length zero to three. There are at most $1+2+4+8=15$.
* From a chosen center $c$ use the trivial walk. Start along either $cx$ or $cy$, in the notation above with $u=c$, and extend by zero to three steps. Also count $cw$, then $cwz$ extended by zero to three steps, and $cws$ extended by zero or one step, where $s$ is the third neighbor of $w$ besides $c,z$. There are at most $1+2\cdot15+1+15+3=50$ walks.

These endpoints cover every ball of radius three around $S$ and around the chosen centers. For $x,y$ a shortest path starting back through $c$ stays inside the ball of radius two about $c$. For $z$ a path starting back through $w$ stays within distance two of $w$, covered by the branches through $c$ and $s$ and the branch through $z$. The count includes a designated walk to each selected vertex, of length zero for $A_0$, one for $x,y$, and two for $z$.

Suppose $u$ is still uncovered. By the distance property of $A_0$ it is at distance at least two from $U$. It is at distance at least four from $S$ and from all chosen centers. Each choice for $u$ fails by maximality. It is disjoint from $S$ and has no edge to $S$. Only its far vertex $z'$ can be within distance two of a member of $S$. Hence the failure must be a whole neighborhood of a vertex $v$ with two neighbors $i,j$ already in $S$ and third neighbor $z'$. The two choices give distinct such $v$ because they have distinct far vertices. Each $v$ can serve at most four uncovered $u$, since from its unique unselected neighbor $z'$ there are at most four two-step continuations avoiding immediate reversal. Here $v$ is at distance three from $u$, since it is adjacent to $S$. With $L$ distinct failure witnesses $v$, there are at most $2L$ uncovered vertices.

Each such $v$ also accounts for at least **two repetitions** in the endpoint count.

1. The walks to $i,j$ can each be extended to $v$ unless $v$ is the preceding vertex in the designated walk. It cannot be a chosen center, because it lies at distance three from an uncovered vertex. Thus the only exception is a far vertex whose predecessor is $v=w$. In that case count the prefix $cw$ instead of extending. At most one of $i,j$ gives this exception, since two different centers would be within distance two, and each center uses just one far vertex. The two walks ending at $v$ are distinct. If a prefix was used, the other walk cannot equal it since its penultimate vertex is selected.
2. Take $i$ without that exception and append the two edges $iv$ and $vj$ to its designated walk. This is allowed and gives an occurrence of $j$ different from its designated one. Indeed its length is at least three, or else it started at a member of $A_0$ and has length two, whereas designated length-two walks start at centers.

The repetitions in the first count end at distinct unselected vertices. Those in the second count end at selected vertices and have distinct penultimate vertices $v$, so are distinct even if the endpoint repeats. This saves at least $2L$ places in the multiset, covering the shortfall and proving (1).

### 2.4. Maximal extension and count

Extend $S$ to a maximal admissible set $A$. Write $a=|A|$ and $D_A=\sum_{v\in A}(3-d_T(v))\ge d$. For $i=0,1,2$ let $n_i$ count vertices outside $A$ with $i$ neighbors in $A$. There are no others. A vertex counted by $n_0$ must be the third neighbor of a degree-three vertex with two neighbors already in $A$, by maximality. Such a degree-three vertex is outside $A$ and witnesses at most one member of $n_0$. This extends the cubic count in [Cabrera-Martínez, Lemma 2.1 and Theorem 2.2](https://www.pmf.ni.ac.rs/filomat-content/2024/38-18/38-18-21-22517.pdf#page=2).

Each chosen center has $x,y$ selected and its third neighbor $w$ already adjacent to $z\in A$. Thus the center counts in $n_2$ but cannot witness any member of $n_0$. We get $n_0+P\le n_2$. Counting edges out of $A$ gives
$$
 t=a+n_0+n_1+n_2\le a+n_1+2n_2-P=4a-D_A-P.
$$
Hence, using (1) and $d\ge D/2$,
$$
 3a\ge M/2+(3d-D+3P)/4\ge (51/100)M+3D/400.
 \tag{2}
$$
In detail $M\le (15d+50P)\cdot 3/2+D/2$, and the second inequality reduces to $210d\ge105D$. Formula (2) also holds for cycles by the earlier bound and $D\le M$. In general $D$ is the number of edges with just one page, since each missing adjacency at a triangle is exactly one such edge.

## 3. Weak retention

Take a maximal matching in $T$ and delete the shared edge of $G$ for each matched pair. No two surviving triangles can share an edge, because their two vertices would be unmatched and adjacent in $T$. This costs at most $t/2\le M/3$. In $K_4$ a single deletion leaves two triangles sharing the opposite edge. Two opposite deletions suffice, proving sharpness.

Work now in any other block. Use $U$ as before. Take a maximal set of $P'$ centers at distance at least two from $U$ and at pairwise distance at least five. The covering by balls of radii one and four gives
$$
 t\le3D+46P',\qquad M\le5D+69P'.
$$
At a center $u$ the three neighbors $x,y,w$ have degree three. Each has two neighbors besides $u$, all outside $\{u,x,y,w\}$. There is no vertex other than $u$ adjacent to all three. Indeed such a triangle would need to use a side containing $p$ from $x$, one containing $q$ from $y$, and one containing $r$ from $w$ since $ab,ac,bc$ are saturated. This requires all of $p,q,r$ as well as a vertex of $abc$.

The three two-element sets thus have union of size at least three. They admit distinct representatives by Hall's theorem. Match each of $x,y,w$ to its representative. These matchings at different centers are disjoint by the radius-two condition. Extend to a maximal matching. All centers remain unmatched, so the cost is at most
$$
 (t-P')/2=M/3-D/6-P'/2\le M/3-M/138.
$$
Adding over blocks proves both retention estimates and all deletion equality assertions.

## 4. Equality for the extremal numbers

Suppose $n\ge3$ and $F_3(n)=2F_2(n)$. An $F_3(n)$ extremizer must consist entirely of $K_4$ and octahedron blocks, apart from isolated vertices. We show that two blocks would allow a better graph on the same vertices.

If two blocks share $v$, choose a neighbor $x$ of $v$ in the first. The second cannot contain $x$. Indeed $vx$ belongs to the first, and even in the case of opposite positions in an octahedron the presence of $vx$ would create triangles on its already saturated edges. Take an edge $yz$ of the second with both ends adjacent to $v$ there. In every block containing $x$ choose an optimal strong output avoiding $x$, and in the second choose one avoiding $y$. Take arbitrary optima elsewhere. Now $x$ is isolated, and $yz$ has no surviving common neighbor, since its original pages were in the second block and $y$ was avoided there. Add the triangle $xyz$. This adds exactly three edges and only one triangle.

If the blocks are vertex-disjoint and there are at least two, isolate one vertex in each of two of them by the optimal choices. These isolated vertices and any third vertex allow another triangle. The same works for one block and any isolated vertex of $G$. Thus only a single block with no isolates remains.

For $n=4$, one triangle is optimal for $F_2$, and the complete graph attains six for $F_3$. For $n=6$, three edge-disjoint triangles with no extra triangle cannot fit. On at most six vertices any three edge-disjoint triangles would have to meet pairwise at three distinct vertices by inclusion-exclusion. These vertices give an extra triangle. Thus $F_2(6)=6$ by two disjoint triangles, and the octahedron gives $F_3(6)=12$ by the general bound. $\square$
