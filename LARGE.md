# Putting the obstruction on large graphs

This supplement to the [deletion theorem](PROOF.md) concerns fixed $r$ sufficiently large and all sufficiently large $n$ depending on $r$. In both deletion problems we can require **either** of the following.

1. At least $n^2\exp(-C_r\sqrt{\log n})$ starting edges, with the full lower bound from the construction in §5 of the proof.
2. At least $c_r F_{r+1}(n)$ starting edges, with half that lower bound on the deletion fraction.

Here $C_r,c_r>0$ depend only on $r$. The second statement in particular gives a sharp order $\Theta(\log r/r)$ for a worst-case deletion fraction even on examples of the correct order of magnitude for fixed $r$. The constants of comparison for the *number* of edges are allowed to depend on $r$. There is no conclusion about an extremizer.

## 1. Keeping the full deletion fraction

Use the following elementary version of the Behrend construction. For fixed $h\ge3$ and all large $m$ there is $D\subseteq[1,m]$ with
$$
 |D|\ge m\exp(-C_h\sqrt{\log m})
$$
such that for $1\le a,b\le h$ and $u,v,w\in D$, equality $au+bv=(a+b)w$ implies $u=v=w$.

Indeed set $k=\lfloor\sqrt{\log m}\rfloor$, $B=\lfloor m^{1/k}\rfloor$ and $l=\lfloor B/(2h)\rfloor$. Use base-$B$ vectors of $k$ digits in $[0,l-1]$ and add one to their encoded numbers. A single squared Euclidean norm occurs on at least $l^k/(1+k(l-1)^2)$ vectors, giving the stated bound because $l\ge m^{1/k}/(8h)$ for large $m$. On this sphere carry-free comparison after canceling the added ones makes $w$ a strict convex combination of $u,v$ in vector form, possible on the same sphere only for equality.

Let $H$ be the example on $h$ vertices supplied by the proof for this $r$, numbered $1,\ldots,h$. Put $m=\lfloor n/(h(h+1))\rfloor$ and use vertices $(i,y)$, $1\le i\le h,\ 1\le y\le(h+1)m$. For each $1\le x\le m$ and $u\in D$, put a copy of $H$ on $(i,x+iu)$ in the indicated order, leaving other vertices isolated. Two different positions determine both $x$ and $u$, so the copies share no edge. Any triangle uses indices $i<j<k'$ and the slopes $u,v,w$ of the edges in positions $ij,jk',ik'$ satisfy
$$
 (j-i)u+(k'-j)v=(k'-i)w.
$$
Thus the slopes and then the intercepts coincide. All pages of each edge belong to its own copy. The edge count is $m|D|\,|E(H)|$ and the deletion cost adds over the copies. This proves the first assertion.

## 2. A constant fraction of the extremal edge count at fixed $r$

We first make the example tripartite. Use two copies $A_0,A_1$ of each row and one copy of each label. Replace a row edge $AB$ by $A_0 B_1,A_1 B_0$ and each incidence edge $Az$ by $A_0 z,A_1 z$. All book sizes are preserved on both copies of each edge, as seen by pairing the pages. The resulting graph $H'$ has twice as many edges.

For any admissible deletion in $H'$, mark an incidence of $H$ if either copy was deleted. An unhit type-$r$ row edge forces deletion of both copies. In the strong problem any hit type-1 row edge forces deletion of at least one copy. Also the number of deleted incidences is at least the number of marks. These are all the lower bounds on deletions used in [§5](PROOF.md#5-the-two-examples). They hold on the original counts with this new marking, so the guaranteed deletion fraction is at least half the one proved there. This uses the row tests directly, without assuming that projecting a deletion to $H$ preserves the lower book condition.

We now use [Alcántara's amplification](https://github.com/juanfran/erdos-600-triangle-thresholds/blob/1a9a2d052be723c943827beced1f0a0dca2cb2f9/extraction.md). With $h'=|V(H')|$ and $t=\lfloor n/h'\rfloor$, take a graph attaining $F_2(t)$. Replace each vertex by an independent class of size $h'$. For every base triangle place one copy of $H'$ with its three parts in the three corresponding classes. Add isolated vertices to reach $n$. An edge belongs to a unique copy since every base edge is in exactly one triangle, and any triangle projects to such a base triangle. Once again all book conditions and deletion costs separate by copy. There are $F_2(t)/3$ copies.

For completeness, sampling $t$ vertices from an $F_2(n)$ extremizer and retaining only edges on sampled triangles gives
$$
 F_2(t)\ge F_2(n)\binom t3/\binom n3 .
$$
Also $F_2(n)\ge F_{r+1}(n)/(1+9(r-1)^2)$ by [Alcántara, §2](https://github.com/juanfran/erdos-600-triangle-thresholds/blob/1a9a2d052be723c943827beced1f0a0dca2cb2f9/proof.md). Indeed the graph on triangles joined when sharing an edge has maximum degree at most $3(r-1)$. Choose triangles greedily at mutual distance at least three, excluding a ball of radius two each time. Their union has no extra triangle, as it would share edges with at least two chosen ones. At least $1/(1+9(r-1)^2)$ of the triangles are chosen, and there were at least $F_{r+1}(n)/3$ triangles to start with. The second assertion follows.
