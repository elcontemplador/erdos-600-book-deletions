# A uniform improvement using new edges

**elcontemplador · 29 December 2026**

In the [notation of Erdős 600](PROOF.md#1-statements), for all $n\ge7$ we have
$$
 F_3(n)\le\frac{99}{50} F_2(n),\qquad
 e(n,3)\le\frac{99}{50} e(n,2)-\frac{49}{50}.
$$
The deletion-only factor is exactly two, even on disjoint unions of tetrahedra. We use the [two-page stability estimate](TWO.md) together with a construction on the same vertices that can change adjacencies. The question of convergence to one remains open.

Let $G$ have $n$ vertices and $M$ edges with one or two pages at every edge. Split it into the blocks of [TWO, §1](TWO.md#1-the-graph-of-triangles). Call $K_4$ and octahedron blocks special. Write $M_e$ for their edge count and $M_s=M-M_e$ for that of all other blocks. We will build a graph with one page per edge and at least $(1/2+1/198)M$ edges.

## 1. The construction

Take two disjoint vertex sets $X,Y$ of the same size, with a bijection $v\mapsto x_v$ from $Y$ to $X$. Initially leave $X$ isolated.

* In the union of nonspecial blocks remove $X$ and all edges thereby left without a triangle. Apply strong retention from [TWO, §2](TWO.md#2-strong-retention) to this graph. All its blocks remain nonspecial, since any remaining $K_4$ or octahedron would already have been a whole special block of $G$.
* Discard each special block with at least two vertices of $X$. In each with exactly one, take a strong optimum avoiding this vertex. This retains half the edges by [TWO, §2](TWO.md#2-strong-retention).
* In a special block disjoint from $X$ and containing exactly one member $v$ of $Y$, choose an edge $ab$ between neighbors of $v$ in this block. Take a strong optimum avoiding $a$ and put back $ab$. Reserve this pair for $v$. In every other special block disjoint from $X$, take any strong optimum.

All edges so far belong to $G$. No triangle can use two blocks. Restoring $ab$ cannot make a triangle, since $a$ had no incident edge in that block and every original page of $ab$ was internal. The only edges still needing a triangle are the reserved ones.

For each pair $ab$ reserved for $v$ add $x_va,x_vb$. To verify the construction, observe that different blocks through $v$ use disjoint sets of neighbors of $v$ **via their own edges**, since every edge belongs to one block. There are no edges of $G$ between two such sets. Such an edge would make a triangle with $v$ across blocks. Thus the neighbors of $x_v$ outside $X$ induce precisely the matching of pairs reserved for $v$. The set $X$ is independent. All new triangles are exactly the intended ones and every edge now has one page. In the count each reservation gains three edges over its block's half.

## 2. Expectation for $n\ge20$

Let $p=1/210$. Take $k\in\{\lfloor np\rfloor,\lceil np\rceil\}$ with expectation $np$. Conditional on $k$, take $X,Y$ uniformly among disjoint pairs of $k$-sets and any bijection as above. Each vertex has probability $p$ of lying in $X$ and probability $p$ of lying in $Y$. Two distinct vertices both lie in $X$ with probability at most
$$
 a=\frac{20}{19}p^2
$$
since $k-1\le np$ and $\mathbb E[k(k-1)]/(n(n-1))\le np^2/(n-1)$. Given $v\in Y$ and $k$, any other vertex lies in $X\cup Y$ with probability $(2k-1)/(n-1)\le1/19$. This holds for $k=1$ since $n\ge20$, and for $k\ge2$ since then $n>210$ and $(2k-1)/(n-1)\le2k/n\le4/210$.

A special block on $l=4$ or 6 vertices has $m=6$ or 12 edges. Its discard probability is at most $15a$. By summing disjoint events over $v$ in the block and using a union bound on the others, its reservation probability is at least $lp(1-5/19)$. Since $3l/m\ge3/2$, its expected contribution including its new edges is at least
$$
 m\left(\frac12+\frac32p\frac{14}{19}-\frac{15}{2}a\right)
 >m\left(\frac12+\frac1{198}\right).
$$

In the nonspecial part let $D$ count the edges with only one page, and let $M',D'$ be the edge count and corresponding one-page count after removing $X$ and cleaning unsupported edges. An edge can lose an endpoint, or lose all its page vertices. With two pages the latter has probability at most $a$, and with one at most $p$. Each intact one-page triangle still certifies its originally one-page edges. Hence
$$
 \mathbb E M'\ge(1-2p-a)M_s-pD,\qquad
 \mathbb E D'\ge (1-3p)D.
$$
By [TWO, (2)](TWO.md#24-maximal-extension-and-count) the expected retention on this part is at least
$$
 \frac{51}{100}(1-2p-a)M_s+
 \left(\frac3{400}(1-3p)-\frac{51}{100}p\right)D
 \ \ge\ \left(\frac12+\frac1{198}\right)M_s.
$$
Adding proves existence without any independence between blocks.

## 3. Small orders

For $7\le n\le19$ take $M=F_3(n)$. We have $M\le n(n+2)/4$ since $d(i)+d(j)\le n+2$ on every edge $ij$ by the book bound. Summing and applying Cauchy–Schwarz gives $4M^2/n\le\sum_i d(i)^2\le(n+2)M$. Thus $M\le99$. By [TWO, §4](TWO.md#4-equality-for-the-extremal-numbers) and integrality,
$$
 F_2(n)-M/2\ge 1/2\ge M/198 .
$$
This completes the proof. $\square$
