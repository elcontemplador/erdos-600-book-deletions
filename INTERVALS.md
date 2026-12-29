# Large gaps on longer intervals

**elcontemplador · 29 December 2026**

This is a fixed-parameter partial result on [Erdős 600](https://erdosproblemaday.com/problem/600). It is independent of the [sharp deletion bounds](PROOF.md). All logs are natural and the arguments of graph functions are integers.

## 1. Results and comparison

Let $F_r(n)=e(n,r)-1$ be the largest size of an $n$-vertex graph with between 1 and $r-1$ triangles at every edge. For fixed $r\ge2$ and $h\ge1$ put
$$
 G(n)=\frac{e(n,r+h)-e(n,r)}{e(n,r)}.
$$

**Theorem A.** Given any sequence $0<u_n<1$ with $\sum_{n\ge3}u_n^h/n<\infty$, the starts $n$ for which
$$
 G(m)\ge u_n^{h+1}\qquad(n\le m\le (1+u_n)n)
$$
have divergent sum of reciprocals.

**Theorem B.** Put $D=\lfloor(r+h-1)/(r-1)\rfloor$. For any fixed $1<\lambda<D$ and any $0<w_n<1$ with $\sum_{n\ge3}w_n/n<\infty$, the starts $n$ for which
$$
 G(m)\ge w_n\qquad(n\le m\le \lambda n)
$$
have divergent sum of reciprocals. The case $r=2,\ h=1$ allows every fixed $\lambda<2$ above one.

**Theorem C.** Suppose $D\ge2$ and define $s=r+h-1-D(r-1)$. If $w_n$ in Theorem B is eventually nonincreasing, the same result holds on the longer interval
$$
 n\le m\le D(1+w_n^{1/(s+1)})n .
$$

For example, for successive thresholds ($h=1$) take $u_n=w_n=1/(\log n\,(\log\log n)^{1+\epsilon})$ for large $n$, with $\epsilon>0$. This gives a relative gap at least $u_n^2$ throughout intervals of length $\lfloor nu_n\rfloor$ for every fixed $r$. For $r=2$ the stronger bound is $u_n$ throughout $[n,2(1+u_n)n]$, in particular throughout $[n,2n]$. The assertions concern many intervals and leave room for arbitrarily large exceptional orders.

**Prior work.** [Alcántara, Theorem 1 and §§3–4](https://github.com/juanfran/erdos-600-triangle-thresholds/blob/1a9a2d052be723c943827beced1f0a0dca2cb2f9/proof.md) proves large gaps on sets of divergent harmonic sum, with extensions to intervals of radius $n/(\log n)^{2+\epsilon}$ for $r\ge3$ and $n/(\log n)^{1+\epsilon}$ for $r=2$, at relative scales corresponding to those radii divided by $n$. We use his partial duplication comparison for $h=1$ and generalize it to $h$ steps. The new ingredient for longer intervals is a minimum that includes future orders at no penalty. This gives a lower bound for every order in a window in a single comparison. For direct comparison with symmetric intervals when $h=1$, recenter those in Theorem A's example at $c(n)=n+\lfloor nu_n/2\rfloor$. Eventually these centers are distinct, since $nu_n$ increases. They are asymptotic to $n$ and allow radius $c(n)u_{c(n)}/3$ for all large starts. On those intervals $u_n^2\ge u_m^2$ by monotonicity. For $r=2$, recentering $[n,2n]$ at $\lfloor 3n/2\rfloor$ gives a radius proportional to the center. For an earlier use of duplication by one vertex see [jartox11](https://erdosproblemaday.com/submission/xnx5kb).

## 2. Comparing two orders

For $n\ge3$ set
$$
 f(n)=\log(n^2/F_r(n)),\qquad q(n)=\log(F_{r+h}(n)/F_r(n)),\qquad a=h+1 .
$$
Here $F_r(n)\ge3$ by using one triangle. We have $G(n)\ge 3q(n)/4$ by $e^x-1\ge x$. Adding isolated vertices gives
$$
 f(m)-f(j)\le 2\log(m/j)\quad(m\ge j\ge3).
 \tag{1}
$$
Also $f(n)\to\infty$. Indeed an admissible graph with $M$ edges has between $M/3$ and $(r-1)M/3$ triangles. By the [triangle removal lemma](https://annals.math.princeton.edu/2011/174-1/p17) these can be met by $o(n^2)$ edges, each meeting at most $r-1$ triangles.

There are constants $K,C\ge1$ depending only on $r,h$ such that
$$
 f(m)\le f(j)+q(m)+K\log^a(m/j)+C/j
 \qquad(m\ge j\ge3).
 \tag{2}
$$
If $j\le m\le Dj$ we also have
$$
 f(m)\le f(j)+q(m)+C/j .
 \tag{3}
$$

To see (2) for $m=j+l\le2j$, take an extremizer on $j$ vertices and give a uniform $l$-subset of vertices one extra independent copy each. Replace every edge by all edges between the two corresponding classes. With $\theta=l/j$ the expected number of lifts per edge is
$$
 1+2\theta+\frac{l(l-1)}{j(j-1)}
 =(1+\theta)^2-\frac{\theta(1-\theta)}{j-1}.
$$
An edge lift has one page per copy of an original common neighbor. To exceed $r+h-1$ pages, at least $h+1$ common neighbors must have been duplicated. This has probability at most $\binom{r-1}{h+1}\theta^{h+1}$ by sampling without replacement. Delete all lifts of overloaded edges and then every remaining edge in no triangle. Each initially deleted lift was on at most $2(r-1)$ triangles, so can account for at most $4(r-1)$ further losses. The last cleanup cannot break any triangle. This gives
$$
 F_{r+h}(m)\ge F_r(j)\left((1+\theta)^2-
 \frac{\theta(1-\theta)}{j-1}
 -4(1+4(r-1))\binom{r-1}{h+1}\theta^{h+1}\right).
$$
For small enough $\theta$ relative to $r,h$ take logs, using $-\log(1-x)\le 2x$ for $0\le x\le1/2$ and $\theta\le2\log(1+\theta)$. This proves (2) there. For all larger $m/j$ use (1), increasing $K$.

For (3) assign each class $\lfloor m/j\rfloor$ or $\lceil m/j\rceil$ copies with total $m$, uniformly among such assignments. No book can exceed $D(r-1)\le r+h-1$. The expected number of lifts per edge is $(m/j)^2-\eta(1-\eta)/(j-1)$ with $\eta$ the fractional part of $m/j$, by the same two-point sampling formula. Logs give (3).

## 3. Forward intervals with a variable length

Let $W(n)$ be the supremum of $u\in[0,1]$ for which $G(m)\ge u^a$ for every $n\le m\le(1+u)n$. We will show
$$
 f(N)\ll_{r,h} 1+\sum_{n=3}^N \frac{W(n)^{a-1}}n .
 \tag{4}
$$
Fix a terminal order $N\ge6$. With $B=2^a K+2$ define
$$
 y(n)=\min_{3\le j\le N}\left(f(j)+B\bigl(\log(n/j)\bigr)_+^a\right)
 \quad(3\le n\le N).
$$
The minimum is nondecreasing in $n$. At any minimizer $j$ let $v=(\log(n/j))_+$. If $j<n$, comparison with $f(n)$ and (1) gives $Bv^a\le2v$. Thus $0\le v\le1$ in all cases. Also $y(3)\le f(3)$ and $f(N)\le y(N)+2$ by (1).

Suppose $n\le N/2$ and $v>0$. Every $n\le m\le (1+v)n$ is an admissible competitor with zero penalty. Hence $f(m)\ge y(n)$ throughout this interval. As $\log(m/j)\le2v$ and $j\ge n/e$, (2) gives
$$
 q(m)\ge (B-2^a K)v^a-Ce/n=2v^a-Ce/n .
$$
If $v^a\ge 2Ce/n$, then $G(m)\ge v^a$ on the whole interval and $W(n)\ge v$. Including the case $v=0$ we have proved
$$
 v^{a-1}\le W(n)^{a-1}+(2Ce/n)^{(a-1)/a}.
$$
Using the same minimizer at $n+1$ gives
$$
 0\le y(n+1)-y(n)
 \le B\big((v+1/n)^a-v^a\big)
 \ll_{r,h} v^{a-1}/n + n^{-a}.
$$
For $n\le N/2$ the additional errors are summable, and for $N/2<n<N$ use $v\le1$, contributing $O_{r,h}(1)$ altogether. Summation gives (4).

Because $f(N)\to\infty$, the series on the right diverges. Terms with $W(n)\le u_n$ contribute a finite sum. For $W(n)>u_n$ the required property holds by downward closure, whether or not the supremum is attained. Since $W(n)\le1$, the sum of reciprocals of those starts diverges. This proves Theorem A.

## 4. A fixed length ratio when full duplication is available

Let $1<\lambda<D$, take $1<\kappa<D/\lambda$ and put
$$
 U(n)=\min\left(1,\min_{n\le m\le\lambda n}G(m)\right).
$$
For a terminal $N$ put $b_n=\min_{n\le j\le N} f(j)$ for $3\le n\le N$. This is nondecreasing, $b_N=f(N)$, and
$$
 0\le b_n-b_j\le 2\log(n/j)\qquad(3\le j\le n).
$$
Indeed, when the difference is positive the minimum for $b_j$ occurs at some $k\in[j,n)$, so (1) applies from $k$ to $n$.

Take $j=\lceil n/\kappa\rceil\ge3$ and $n\le N/\lambda$. When $b_n>b_j$ use the same $k$. For every $m\in[n,\lambda n]$ one has $k<m<Dk$. By (3),
$$
 q(m)\ge f(m)-f(k)-C/k\ge b_n-b_j-C\kappa/n .
$$
Thus $b_n-b_j\ll_{r,h,\lambda,\kappa} U(n)+1/n$, also when the difference is zero or $U(n)=1$, since $b_n-b_j\le2\log\kappa$.

Sum with weight $1/n$. For every sufficiently large integer $t\le N/(\kappa\lambda)$, the increment $b_{t+1}-b_t$ is counted for all integers $t+1\le n\le\kappa t$, with total weight bounded below by a positive constant depending on $\kappa$. All increments are nonnegative. The omitted initial range costs $O_{\kappa}(1)$ by (1) and $b_3\le f(3)$, and the final range costs $O_{\kappa,\lambda}(1)$ by the bound on $b_N-b_j$. Consequently
$$
 f(N)\ll_{r,h,\lambda}1+\sum_{n=3}^N U(n)/n,
$$
where $\kappa$ can be chosen in terms of $\lambda,D$. Divergence and removal of the terms with $U(n)\le w_n$ prove Theorem B. $\square$

## 5. Reaching the endpoint for nonincreasing thresholds

Assume $D\ge2$ and let $s=r+h-1-D(r-1)$, so $0\le s<r-1$. There is a constant $K'$ depending only on $r,h$ such that for $0\le z\le1$,
$$
 f(m)\le f(j)+q(m)+K'(z^{s+1}+1/j)
 \qquad(j\le m\le D(1+z)j).
 \tag{5}
$$
This is (3) up to $Dj$. Above $Dj$ and up to $(D+1)j$, use classes of size $D$ with a uniform subset of $m-Dj$ classes increased by one. The expected number of lifts per edge is again $(m/j)^2-\eta(1-\eta)/(j-1)$ with $\eta=(m-Dj)/j\le Dz$. An overload needs at least $s+1$ increased common neighbors. It has probability at most $\binom{r-1}{s+1}\eta^{s+1}$. There are at most $(D+1)^2$ lifts per edge and at most $(D+1)(r-1)$ pages per lift. The same repair and logarithm estimate as in §2 proves (5) for sufficiently small $z$. For larger $z$ use $f(m)-f(j)\le 2\log(2D)$.

Fix $N$ and the suffix minima $b_n$ from §4. Use dyadic blocks $[L,R)$, $R=2L$, with $L$ a power of two, starting at an order where $w_n$ is nonincreasing and ending as long as $R\le N/(2D)$. Their increments $d=b_R-b_L$ sum to $f(N)-O_{r,h,w}(1)$ by the endpoint bounds in §4. Put $\tau_L=(K'+2)(1/L+w_L)$. These quantities are summable over the dyadic $L$, by comparison with the preceding dyadic block of $\sum w_n/n$.

In each block consider those $n\in[L,R)$ with
$$
 b_L+\tau_L\le b_n\le b_R-\tau_L .
$$
They have sum of reciprocals at least $d/2-\tau_L-1/L$. Indeed the increments $b_{n+1}-b_n$ starting below the band sum to at most $\tau_L+2/L$ by monotonicity and the bound $b_{n+1}-b_n\le2/n$. Those starting above the band sum to at most $\tau_L$. Thus the increments starting in the band total at least $d-2\tau_L-2/L$, a valid lower bound even for an empty band.

For such $n$, $b_L$ has a minimizer $k_1\in[L,n)$ and $b_n$ has one $k_2\in[n,R)$. If $n\le m\le R$, compare $f(m)\ge b_n$ with $f(k_1)=b_L$ using (5) with $z=0$, since $R\le Dk_1$. If $R\le m\le D(1+w_n^{1/(s+1)})n$, compare $f(m)\ge b_R$ with $f(k_2)=b_n$ using (5) with $z=w_n^{1/(s+1)}$. These orders all lie at most at $N$. Both estimates give
$$
 q(m)\ge \tau_L-K'(1/L+w_L)\ge 2w_n .
$$
Thus $G(m)\ge w_n$ on the promised interval. Summing over the blocks gives the quantitative conclusion
$$
 \sum_{\substack{3\le n\le N\\ n\ \text{satisfies Theorem C's interval condition}}}\frac1n
 \ \ge\ \frac{f(N)}2-O_{r,h,w}(1).
$$
Since $f(N)$ tends to infinity, the harmonic sum of all good starts diverges. $\square$
