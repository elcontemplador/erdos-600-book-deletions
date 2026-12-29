# Sharp deletion costs for lowering the maximum number of triangles on an edge

**elcontemplador · 29 December 2026**

This is a partial result on [Erdős problem 600](https://erdosproblemaday.com/problem/600). It determines the asymptotic cost of a specific operation in the worst case. The two fixed-parameter limits in the original problem remain open.

## 1. Statements

All graphs are finite, simple and undirected. A page of an edge is a triangle containing it. Its book size is the number of its pages. Write $F_r(n)$ for the maximum number of edges on $n$ vertices with every book size in $[1,r-1]$. Thus the threshold in [Erdős (1987), pp. 226–227](https://www.renyi.hu/~p_erdos/1987-28.pdf) in its [current formulation](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/600.lean) is $e(n,r)=1+F_r(n)$.

Start with a graph with at least one edge and all book sizes in $[1,r]$, where $r\ge2$ is an integer. In the **strong** problem delete as few edges as possible to leave every remaining book size in $[1,r-1]$. In the **weak** problem zero is also allowed. The empty edge set is allowed as output. Let $\rho_r$ and $\sigma_r$ respectively be the suprema, over the starting graphs, of the minimum fraction of edges deleted. Logs are natural.

**Theorem.** As $r\to\infty$,
$$
  \rho_r=(1+o(1))\frac{\log r}{r},
  \qquad
  \sigma_r=\left(\frac12+o(1)\right)\frac{\log r}{r}.
$$

More precisely, writing $\ell=\log r$, we obtain
$$
 \ell-2\log\ell-O(1)\le r\rho_r\le \ell-\log\ell+O(1),
 \qquad
 \ell-3\log\ell-O(1)\le 2r\sigma_r\le \ell+2.
$$

In particular, uniformly in $n$ for large $r$,
$$
  1\le \frac{e(n,r+1)}{e(n,r)}
  \le \frac{1}{1-\rho_r}\le 1+\frac{\ell-\log\ell+O(1)}{r}.
$$
Indeed $F_r(n)\ge(1-\rho_r)F_{r+1}(n)$. There is **no** corresponding lower bound above 1 on this ratio from the examples. They need not be extremizers.

**Background.** [Juanfran Alcántara, Theorem 2](https://github.com/juanfran/erdos-600-triangle-thresholds/blob/1a9a2d052be723c943827beced1f0a0dca2cb2f9/proof.md) and its [companion proof](https://github.com/juanfran/erdos-600-triangle-thresholds/blob/1a9a2d052be723c943827beced1f0a0dca2cb2f9/extraction.md) introduce this obstruction and give $\Omega(\log\log r/r)\le\sigma_r\le\rho_r=O(\log r/r)$. We use his random deletion strategy with special treatment of one-page edges. For the lower bounds we use a single family of subsets as vertices. Conditional on the common labels the two endpoints have the same distribution. A weighted second moment links deletion on edges with one page to survival on edges with $r$ pages.

## 2. Upper bounds

Write $M$ for the starting number of edges and $\ell=\log r$. All estimates below hold for sufficiently large $r$.

For the weak bound independently delete each edge with probability $\ell/(2r)$, then delete each edge still having $r$ pages. Such an edge had to keep all its $2r$ distinct side edges, an event of probability at most $1/r$. This gives $2r\sigma_r\le\ell+2$ by expectation.

For the strong bound call original edges with one page **light**, and the rest **heavy**. A page of $e$ has two side edges besides $e$. Let $M_1$ be the number of light edges, $H=M-M_1$ and $B$ the number of light edges whose unique page contains another light edge. Set
$$
 \lambda=\ell-\log\ell+\log 32,\quad p=\lambda/(2r),\quad a=e^{-\lambda}=\ell/(32r).
$$
All classifications use the starting graph.

1. Independently delete each heavy edge with probability $p$.
2. For each original $r$-page edge still having $r$ pages and having at least one light side, choose one light side and delete the union of the choices.
3. Delete every edge that still has $r$ pages. Finally delete all surviving edges in no triangle. This last operation destroys no triangle.

For an original $r$-page edge $e$ let $b_e$ count its light sides and $d_e$ its pages with two light sides. Then $(b_e-r)_+\le d_e$, $\sum_e b_e\le2M_1$ and $\sum_e d_e\le B/2$. Indeed each light edge has a unique triangle and in a triangle with two light edges at most one edge has $r$ pages.

The probability of $e$ requiring a choice in round 2 is at most
$$
 (1-p)^{2r-b_e}\le a e^{p b_e}
 \le a+\frac{b_e\sqrt a}{r}+\frac{d_e}{r}.
$$
For the last inequality, interpolate the convex function $a e^{p b}$ between its values $a,\sqrt a,1$ at $b=0,r,2r$, using the two separate chords. The expected number of choices is at most $Ha+2M_1\sqrt a/r+B/(2r)$. Charge all three edges of each chosen triangle. This covers any lost edge on a page broken in round 2, because the deleted light edge had just that one page.

Every specified edge has probability at most $a$ of still having $r$ pages at the start of round 3. It would need to have had no light sides and to have kept all $2r$ heavy sides in round 1. In particular no edge then deleted for having $r$ pages belongs to an original triangle with a light edge.

We bound the other losses by events in the original probability space, **without conditioning** on the round 2 charges. Each uncharged light edge that is lost must have lost its page to a heavy side in round 1. Summing these event probabilities over all light edges gives at most $2pM_1-pB$. For each heavy edge fix two original pages. If the edge is lost and not charged, at least one of the following occurs.

* The edge itself was deleted in round 1, with probability $p$.
* Both fixed pages lost a side in round 1, with probability at most $4p^2$ since their side pairs are disjoint.
* One of the five edges of the fixed pages was deleted for having $r$ pages in round 3, with probability at most $5a$ in total.

Otherwise a fixed page would survive through the final cleanup. Adding these bounds to the charges, the expected loss is at most
$$
 2pM_1+H(p+4p^2+8a)+6M_1\sqrt a/r+B(3/(2r)-p)
 \le M(\lambda+6\sqrt a)/r .
$$
Here $4p^2+8a\le p$ and $3/(2r)\le p$ for large $r$. This proves $r\rho_r\le\ell-\log\ell+O(1)$.

## 3. Pairs of subsets with a prescribed intersection

Put
$$
 s=\lceil r\ell^2\rceil,\quad P=r^8,\quad
 \mathcal V=\binom{[P]}s,\quad N=|\mathcal V|.
$$
An incidence is a pair $(A,z)$ with $A\in\mathcal V$ and $z\in A$. For now mark any set of incidences. Write $S_A\subseteq A$ for the labels marked at $A$, $t=\sum_A|S_A|$ and
$$
 p_z=\Pr(z\in S_A\mid z\in A),\qquad
 L=\frac1P\sum_{z=1}^P(2p_z-p_z^2).
$$
Here $A$ is uniform on $\mathcal V$. Double counting gives
$$
 \frac{t}{Ns}=\frac1P\sum_z p_z,\qquad
 \frac{t}{Ns}\le L\le \frac{2t}{Ns}.
 \tag{1}
$$
Call a pair $A,B$ hit if some common label is marked at either end. A pair of type $j$ has $|A\cap B|=j$. Only types $1$ and $r$ will be used.

**Lemma.** For a uniform pair of type 1, the probability of a hit is $L+O(s^2/P)$. If $0\le L\le\ell/r$, the probability of **no** hit on a uniform pair of type $r$ is at least $e^{-rL}/2$ for all sufficiently large $r$. Both estimates are uniform over markings.

**Proof.** First select a uniform $j$-set $I\subset[P]$ and then two independent uniform extensions $A,B$ to $s$-sets. The chance of an additional common label is at most $(s-j)^2/(P-j)$ by the first moment. Conditional on no such label, this gives the uniform pair of type $j$ by symmetry. Testing for hits just on $I$ in the independent experiment therefore changes each probability by at most $O(s^2/P)$. This proves the first assertion by conditioning on the sole label.

Now take $j=r$. Define
$$
 f(I)=\Pr(I\cap S_A=\varnothing\mid I),\quad
 w_z=1-p_z,\quad W(I)=\prod_{z\in I}w_z.
$$
The probability of avoiding marks on $I$ at both ends is $\mathbb E f(I)^2$. By Cauchy–Schwarz this is at least
$$
 \frac{(\mathbb E f(I)W(I))^2}{\mathbb E W(I)^2}.
 \tag{2}
$$
The denominator is positive in the stated range since at least $(1-L)P$ weights are positive. Sampling $r$ labels independently, then conditioning them to be distinct, gives
$$
 \mathbb E W(I)^2\le
 \frac{(1-L)^r}{1-\binom r2/P}.
 \tag{3}
$$

For the numerator we may instead sample $A$ uniformly and then $I$ uniformly among its $r$-subsets. Within $A$ give label $z$ weight $a_z=w_z{\bf1}_{z\notin S_A}$ and let $D_A=\sum_{z\in A}(1-a_z)$. After any fewer than $r$ draws without replacement, the mean remaining weight is at least $(1-D_A/(s-r+1))_+$, where $x_+=\max(x,0)$. Iterating conditional expectations of the product of nonnegative weights gives
$$
 \mathbb E f(I)W(I)
 =\mathbb E_A\mathbb E_{I\subset A,\ |I|=r}\prod_{z\in I}a_z
 \ge \mathbb E_A\left(1-\frac{D_A}{s-r+1}\right)_+^r
 \ge \left(1-\frac{sL}{s-r+1}\right)_+^r.
 \tag{4}
$$
The last step uses convexity and $\mathbb E_A D_A=sL$, since a uniform incidence has uniform label $z$, with conditional mean weight $w_z^2$.

Equations (2)–(4) give at least
$$
 \left(1-\binom r2/P\right)
 \frac{(1-sL/(s-r+1))^{2r}}{(1-L)^r}
 =\exp(-rL+o(1)).
$$
The positive part is unnecessary for large $r$. The log error is $O(r^2/P+r^2L/s+rL^2)=o(1)$ uniformly in the stated range. Since $s^2/P=o(1/r)$, conditioning on exact intersection preserves the claimed lower bound. $\square$

## 4. A sparse graph on the rows

Call members of $\mathcal V$ rows. Construct a graph $J$ on these $N$ rows. Use the parameters
$$
 \begin{array}{c|ccc}
 &D & d & x_0\\ \hline
 \text{strong} &s/4 &\lceil\ell^2\rceil &\ell-2\log\ell-10\\
 \text{weak}   &s/(4\ell)&0 &\ell-3\log\ell-10
 \end{array}
$$
In each case $J$ will be triangle-free, with at most $ND$ edges of type $r$, at most $Nsd$ edges of type 1, and no other edges. For each incidence $(A,z)$ there will be at most $r$ neighbors of $A$ containing $z$.

For a marking put $x=rL$. We require two estimates simultaneously over all markings.

* If $x\le x_0$, the number of unhit type-$r$ edges is at least $ND e^{-x}/8-N$.
* In the strong case, the number of hit type-1 edges is at least $Nsd(1-6/\ell)L-N$, with **no** restriction on $x$.

Here is the construction, including the cost of obtaining a simple triangle-free graph.

### 4.1. Edges with many pages

The graph of all pairs of type $r$ has degree
$$
 K=\binom{s}{r}\binom{P-s}{s-r}.
$$
Include each such unordered pair independently with probability $D/K$. The degree $K$ grows faster than every power of $r$, for example by $\binom ab\ge(a/b)^b$. The total edge count is at most $ND$ with probability tending to one by a binomial tail bound.

For fixed marks with $x\le x_0$, the expected number of unhit edges is at least $ND e^{-x}/4$ by §3. Failure to reach half this mean has probability at most $\exp(-ND e^{-x}/32)$ by the multiplicative Chernoff bound. The relevant markings number at most $\exp(2Ns\ell^2/r)$ for large $r$. Indeed (1) gives $t\le Ns\ell/r$. Sum $\binom{Ns}{t}$ up to this cutoff using $\binom ab\le(ea/b)^b$ at the upper end and $\log(er/\ell)=(1+o(1))\ell$. For both parameter choices $D e^{-x_0}=s e^{10}\ell^2/(4r)$. The union bound gives at least $ND e^{-x}/8$ unhit edges for every such marking at once.

### 4.2. Edges with a single page

Only the strong construction needs this step. For each label $z$ the set $\mathcal V_z$ of rows containing it has size $h=Ns/P$. On it take $d$ independent uniform random permutations, independently over labels and independently of §4.1. For each permutation $\pi$ record all $h$ arcs $(A,\pi(A))$ with label $z$. There are $Nsd$ arcs in total. Later we discard loops, extra intersections and repeated pairs and forget orientations.

With probability tending to one, simultaneously for every $z$ and every subset $T\subseteq\mathcal V_z$ of size $u>0$, the number $X$ of arcs at this label with both ends in $T$ satisfies
$$
 X\le du(q+6/\sqrt d),\qquad q=u/h.
 \tag{5}
$$
Indeed, for $\theta>0$ the exponential moment for one permutation is at most $(1+q(e^\theta-1))^u$. Expand the product over $A\in T$ of $1+(e^\theta-1){\bf1}_{\pi(A)\in T}$. The probability that $i$ specified rows all map into $T$ is at most $q^i$ by sampling without replacement. Thus $\mathbb E e^{\theta X}\le\exp(duq(e^\theta-1))$. With $b=\log(e/q)$ and $\theta=b/\sqrt d$, the log probability of violating (5) is at most
$$
 -6ub+duq(e^\theta-1-\theta)
 \le -6ub+u q b^2 e^{b/2}/2
 \le -5ub
$$
since $\sqrt d\ge2$ and $q b e^{b/2}/2=b e^{1-b/2}/2\le1$. There are at most $e^{ub}$ choices of $T$ of that size. Since $u\log(eh/u)\ge\log(eh)$, the sum of the failure bounds over all sizes and labels is at most $Ph(eh)^{-4}=o(1)$.

Take for $T$ the rows marked at $z$. Then $q=p_z$ and the number of arcs with at least one end in $T$ is $2du-X$. Summing (5) over labels, including zero contribution for empty sets, gives at least
$$
 Nsd\left(L-\frac{6}{\sqrt d}\frac{t}{Ns}\right)
 \ge Nsd(1-6/\ell)L
$$
arcs hit at their own labels.

### 4.3. Cleaning the graph

The following operations discard at most $N$ edges or arc records in total with probability tending to one.

1. Delete any arc whose ends have another label in common besides its assigned one, including loops. The expected number is at most $Nsd(s-1)^2/(P-1)=o(N)$ by conditioning on the first row. Keep only one arc of each remaining unordered pair. Any repetition must be at the same label. The expected number of repetitions to discard is $O(Pd^2)=o(N)$. Indeed for a fixed label and unordered pair of distinct rows, two distinct arc specifications have joint probability at most $1/(h(h-1))$, including the two opposite orientations in a single permutation. Sum over $O(h^2)$ pairs and $O(d^2)$ choices of two specifications.
2. Bound the contributions to each incidence. Type-1 edges now contribute at most $2d$ neighbors at label $z$ of any $A\in\mathcal V_z$, by the permutations. The number $Y$ of type-$r$ neighbors of $A$ containing $z$ is a sum of independent indicators with mean $Dr/s\le r/4$, by symmetry among the $s$ labels of $A$. When $Y>r-2d$ discard those $Y$ edges. We have $\mathbb E[Y{\bf1}_{Y>r-2d}]\le (r/4)\exp(-c r)$ for an absolute $c>0$. Sum over indicators, conditioning each in turn to equal one. The remaining sum must reach $r/2$ for large $r$, and its exponential moment at $\log 2$ is at most $\exp(r/4)$. This costs $o(N)$ in expectation over the $Ns$ incidences.
3. Remove every edge in a triangle of rows. For distinct rows $A,B$ give the pair weight $w_{AB}=D/K$ in type $r$, $4d/h$ in type 1, and zero otherwise. The probability that all three edges of a specified triangle are present after the first two operations is bounded by the product of their three weights. For type 1 sum over at most $2d$ choices of permutation and orientation for each edge at its unique label. In one permutation, $j\le3$ distinct prescribed arcs have probability zero if incompatible and otherwise at most $(2/h)^j$ for large $h$. The other permutation and type-$r$ choices are independent before cleaning. The maximum row sum of weights is at most $D+4ds$ since at most $sh$ other rows meet a given row. Bounding the closing edge by the largest weight, the expected number of triangles is at most
$$
 N(D+4ds)^2\max(D/K,4d/h)=o(N).
$$

Markov's inequality now gives the claimed cost. Fix a realization satisfying all bounds. These operations only remove edges or records, so the two simultaneous lower bounds at the start of §4 follow by subtracting $N$. The surviving arcs, viewed as unordered edges, are hit at their own label exactly when they are hit as row pairs. This finishes the construction of $J$.

## 5. The two examples

Add an independent set of $P$ label vertices to $J$ and all $Ns$ incidence edges $Az$, $z\in A$. Delete incidence edges lying in no triangle.

Every triangle consists of a row pair and one common label, since $J$ is triangle-free. Therefore each row edge of type $j$ has exactly $j$ pages, each surviving incidence edge has between 1 and $r$ pages, and the graphs are nonempty by §4 with no marks.

For any proposed deletion mark precisely the deleted incidence edges. Incidences absent before deletion are left unmarked. They do not occur on any page of a row edge. Every unhit type-$r$ edge has to go, or it keeps all $r$ pages. In the strong problem every hit type-1 edge has to go too, because it loses its only page. Deletions of other row edges cannot affect these tests.

**Weak example.** The total number of edges is at most $Ns(1+1/(4\ell))$. If $x\ge x_0$, then (1) forces $t\ge Ns x_0/(2r)$ deletions. If $x\le x_0$, the unhit type-$r$ edges alone give at least
$$
 ND e^{-x_0}/8-N=Ns e^{10}\ell^2/(32r)-N\ge Ns x_0/(2r).
$$
This gives $2r\sigma_r\ge\ell-3\log\ell-O(1)$.

**Strong example.** There are at most $Ns(d+2)$ edges. Multiply the number of deletions by $r/(Nsd)$. The hit type-1 edges alone give at least $(1-6/\ell)x-r/(sd)$. If $x\le x_0$, the additional unhit type-$r$ edges give at least
$$
 \frac{r e^{-x}}{32d}-\frac r{sd}
 =\frac{e^{10}\ell^2}{32d} e^{x_0-x}-\frac r{sd}
 \ge x_0-x-\frac r{sd}.
$$
Thus in all cases this scaled cost is at least $(1-6/\ell)x_0-2r/(sd)$. Dividing by $1+2/d$ gives $r\rho_r\ge\ell-2\log\ell-O(1)$. Together with §2 this proves the theorem. $\square$
