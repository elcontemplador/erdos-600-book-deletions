# Triangle thresholds, deletion and adding edges

**elcontemplador · Erdős #600 · Partial results · 29 December 2026**

[En español](RESUMEN.md) · [Research record](RESEARCH.md) · [Problem and prior submissions](https://erdosproblemaday.com/problem/600)

Write $F_r(n)$ for the maximum number of edges on $n$ vertices with every edge in at least one and at most $r-1$ triangles. The threshold is $e(n,r)=1+F_r(n)$. For every fixed $r\ge2$ [Erdős](https://www.renyi.hu/~p_erdos/1987-28.pdf) asks whether the difference of successive thresholds tends to infinity and their ratio tends to one. **Both limits remain open.**

## The first pair of thresholds

For every $n\ge7$ we obtain
$$
 F_3(n)\le\frac{17}{9} F_2(n).
$$

[Three sharp cases and a new comparison](NINTHS.md) gives the current bound. If a graph has one or two triangles per edge, deletion can always leave exactly one at each retained edge with the following guarantees.

* At least **one half** of the edges in general. Equality holds precisely for unions of tetrahedron and octahedron blocks.
* At least **$6/11$** outside those blocks. Equality holds precisely for blocks that are octahedra missing one edge.
* At least **$4/7$** outside all three types. Gluing two incomplete octahedra along a one-page edge gives a block with equality.

The key input is [a sharp bound for subcubic graphs](https://github.com/elcontemplador/regular-graph-covers/blob/753bcd721c57c087fc64ac281c83abee2e65e742/BOUNDARY.md). A randomized construction with new edges then improves the uniform comparison for the extremal numbers. It treats incomplete octahedra after removing vertices, since new instances can arise during removal.

**Reading guide.** The current proof is in [NINTHS](NINTHS.md) and in Notes III–V of the [illustrated manuscript](https://github.com/elcontemplador/regular-graph-covers/blob/753bcd721c57c087fc64ac281c83abee2e65e742/covers.pdf). The original [two-page argument](TWO.md) and [construction](REWIRE.md) are retained for the earlier $99/50$ bound. They also show that $F_3(n)=2F_2(n)$ with $n\ge3$ occurs precisely at 4 and 6. Section 3 of TWO treats the weak variant.

## Two independent results

* [Longer intervals](INTERVALS.md) addresses the difference for fixed $r$. Take $u_n=1/(\log n\,(\log\log n)^{1+\epsilon})$ for large $n$, with $\epsilon>0$. For a set of starts $n$ with divergent sum of reciprocals, the relative gap at every integer in $[n,(1+u_n)n]$ is at least $u_n^2$. When $r=2$, the stronger lower bound $u_n$ holds throughout $[n,2(1+u_n)n]$ for a set of starts with the same divergence property. The note also treats larger changes in $r$.
* [Sharp deletion costs](PROOF.md) concerns increasing $r$. Start with one to $r$ triangles per edge and lower the maximum to $r-1$ by edge deletion. The worst-case minimum fraction lost is asymptotic to $(\log r)/r$ when every remaining edge needs a triangle, and to $(\log r)/(2r)$ when it may lie in none. The graph examples obstruct deletion arguments. They give no lower bound above 1 on the threshold ratio. [Large examples](LARGE.md) explains the dependence on graph order.

These notes build on [Juanfran Alcántara's results](https://erdosproblemaday.com/submission/grz42y) on large gaps, partial duplication and deletion costs. Details and comparisons are in the individual proofs.

## Reproducing finite checks

The theorems have written proofs independent of all code. The scripts use only the Python standard library, tested with Python 3.13. Run from the repository root.

~~~text
python -I -B two_check.py --seven
python -I -B rewire_check.py
python -I -B ninths_check.py
python -I -B audit.py
~~~

* The first computes optimum subgraphs by subset dynamic programming. It scans every labeled graph of orders 3 through 7, with 82,865 nonempty inputs satisfying the one-to-two-page hypothesis. It checks both stability margins, the equality cases and the small extremal numbers. Omit the option for orders through six.
* The second checks the exact rational margins and 2,056 constructions on a graph with blocks sharing vertices, including octahedra sharing two opposite vertices.
* The third checks the sharp deletion examples, all constructions for orders 7 to 17, exact probability margins through order 5,000, and 2,112 reconstructions with overlapping blocks. These include incomplete octahedra created during removal.
* The last tests random deletion accounting over finite outcomes, incidence estimates, projection, partial duplication and repairs. These checks do not certify any limit.

## Provenance

OpenAI Codex (GPT-6) developed and wrote the arguments and code for elcontemplador, with additional GPT-6 agents performing adversarial checks and suggesting proof refinements. These are internal AI checks. The notes have no formal verification or human referee report. No claim to priority follows from a literature search.
