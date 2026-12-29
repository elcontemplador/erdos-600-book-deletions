"""Exact finite checks for the arguments in PROOF, LARGE and INTERVALS.

Run python -I -B audit.py with Python 3.10 or later. No third-party modules.
These tests illustrate the arguments. They cannot certify the limits.
"""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, permutations
from math import comb, factorial
from random import Random


def need(statement, *message):
    if not statement:
        raise ArithmeticError(message)


def subsets(items):
    items = tuple(sorted(items))
    for k in range(len(items) + 1):
        for seq in combinations(items, k):
            yield frozenset(seq)


def edge(x, y):
    need(x != y, "loop")
    return (x, y) if x < y else (y, x)


def pages(graph):
    """Return all pages as sets of three edges, in an edge-indexed table."""
    g = frozenset(graph)
    tab = {e: set() for e in g}
    vertices = {x for e in g for x in e}
    for v in combinations(sorted(vertices), 3):
        triangle = frozenset(combinations(v, 2))
        if triangle <= g:
            for e in triangle:
                tab[e].add(triangle)
    return tab


def clean(graph):
    return frozenset(e for e, val in pages(graph).items() if val)


def check_rounds(g, tab, r, first, reverse):
    """Run the rounds and independently check the charged exceptional events."""
    light = {e for e in g if len(tab[e]) == 1}
    after1 = pages(g - first)
    chosen = set()
    for e, book in after1.items():
        sides = {f for page in book for f in page if f in light}
        if len(book) == r and sides:
            chosen.add((max if reverse else min)(sides))
    charged = {f for e in chosen for page in tab[e] for f in page}
    after2 = pages(g - first - chosen)
    third = {e for e in after2 if len(after2[e]) == r}
    for e in third:
        need(all(not(page & light) for page in tab[e]), "round 3", e)
    result = clean(g - first - chosen - third)
    need(all(1 <= len(book) < r for book in pages(result).values()), "book")
    for e in g - result - charged:
        if e in light:
            need(next(iter(tab[e])) & first, "light", e)
        elif e not in first:
            # Try every choice of the two witness pages.
            for u, v in combinations(tab[e], 2):
                need((u & first and v & first) or (u | v) & third,
                     "unaccounted heavy", e)
    return len(chosen), len(third), len(g - result - charged)


def round_audit():
    graph_count = assignments = second = third = uncharged = 0
    table = {}
    for n in range(3, 7):
        full = tuple(combinations(range(n), 2))
        thresholds = [1] * (n + 1)
        for g in subsets(full):
            if not g:
                continue
            tab = pages(g)
            if not all(tab.values()):
                continue
            graph_count += 1
            r = max(map(len, tab.values()))
            for j in range(r + 1, n + 1):
                thresholds[j] = max(thresholds[j], len(g) + 1)
            if r < 2:
                continue
            light = {e for e in g if len(tab[e]) == 1}
            multiple = {e for e in light if len(next(iter(tab[e])) & light) >= 2}
            b = d = 0
            for book in tab.values():
                if len(book) != r:
                    continue
                counts = [len(t & light) for t in book]
                b += sum(counts)
                d += counts.count(2)
                need(sum(counts) - r <= counts.count(2), "pages")
            need(b <= 2*len(light) and 2*d <= len(multiple), "side counts")
            heavy = sorted(g - light)
            if n < 6:
                choices = subsets(heavy)
            else:
                choices = (frozenset(), frozenset(heavy),
                           frozenset(heavy[::2]), frozenset(heavy[1::2]))
            for deleted in choices:
                for reverse in (False, True):
                    x, y, z = check_rounds(g, tab, r, deleted, reverse)
                    assignments += 1
                    second += bool(x)
                    third += bool(y)
                    uncharged += bool(z)
        table[n] = thresholds[2:]
    need(table == {3:[4,4], 4:[4,7,7], 5:[7,9,11,11],
                   6:[7,13,13,16,16]}, "thresholds", table)
    need(min(second, third, uncharged) > 0, "inactive check")
    print("Round tests. Graphs, cases, nonempty second and third rounds,",
          "uncharged losses", graph_count, assignments, second, third, uncharged)
    print("Thresholds e(n,2),...,e(n,n)", table)


def marks_test(universe, s, j, rows, pairs, selected):
    """Count both experiments, keeping repeated rows in the first experiment."""
    marked = set(selected)
    p = {}
    for z in universe:
        p[z] = Q(sum((i,z) in marked for i in range(len(rows))),
                 sum(z in A for A in rows))
    L = sum(2 * x - x*x for x in p.values()) / len(universe)
    density = Q(len(marked), len(rows)*s)
    need(density <= L <= 2*density, "mean marks")
    Ef2 = Efw = Ew2 = Q(0)
    for I in combinations(universe, j):
        wt = Q(1)
        for z in I:
            wt *= 1-p[z]
        extending = [i for i,A in enumerate(rows) if set(I) <= A]
        f = Q(sum(all((i,z) not in marked for z in I) for i in extending),
              len(extending))
        Ef2 += f*f
        Efw += f*wt
        Ew2 += wt*wt
    total = comb(len(universe), j)
    Ef2, Efw, Ew2 = (z/total for z in (Ef2,Efw,Ew2))
    need(Efw*Efw <= Ef2*Ew2, "weighted second moment")
    need(Ew2*(1-Q(comb(j,2),len(universe))) <= (1-L)**j, "weight")
    need(Efw >= max(0,1-s*L/(s-j+1))**j, "product")
    if j == 1:
        need(Ef2 == 1-L, "single label")
    direct = Q(sum(not any((x,z) in marked or (y,z) in marked
                           for z in rows[x] & rows[y]) for x,y in pairs),len(pairs))
    extra = 1-Q(comb(len(universe)-s,s-j),comb(len(universe)-j,s-j))
    need(abs(direct-Ef2) <= extra <= Q((s-j)**2,len(universe)-j), "conditioning")
    return abs(direct-Ef2)


def marking_audit():
    rng = Random(600)
    cases = 0
    correction = Q(0)
    for P,s,j in ((4,2,1),(6,3,2),(9,4,2),(9,4,3)):
        universe = range(P)
        rows = list(map(frozenset, combinations(universe,s)))
        pairs = [(i,k) for i,k in combinations(range(len(rows)),2)
                 if len(rows[i] & rows[k]) == j]
        incidences = [(i,z) for i,A in enumerate(rows) for z in A]
        if P == 4:
            choices = subsets(incidences)
        else:
            choices = [[(i,z) for i,z in incidences if z < t] for t in range(P+1)]
            choices += [[(i,z) for i,z in incidences if i % 4 < t] for t in range(5)]
            choices += [[(i,z) for i,z in incidences if rng.randrange(100)<t]
                        for t in range(100)]
        for selected in choices:
            correction = max(correction,marks_test(universe,s,j,rows,pairs,selected))
            cases += 1
    need(correction > 0, "conditioning should matter in these controls")
    print("Incidence tests. Markings, largest exact conditioning change",
          cases, correction)


def arc_audit():
    cases = 0
    for h in range(1,8):
        for u in range(1,h+1):
            # By symmetry use the first u rows.
            T = set(range(u))
            freq = Counter()
            for pi in permutations(range(h)):
                x = len({pi[i] for i in T} & T)
                freq[x] += 1
                hits = sum(i in T or pi[i] in T for i in range(h))
                need(hits == 2*u-x, "arc count")
                cases += 1
            for k in range(u+1):
                coeff = Q(sum(c*comb(x,k) for x,c in freq.items()), factorial(h))
                need(coeff == Q(comb(u,k)**2,comb(h,k)), "hypergeometric")
                need(coeff <= comb(u,k)*Q(u,h)**k, "moment bound")
    print("Permutation tests. Pairs of permutations and initial segments", cases)


def example_checks():
    # A two-page pair, two single-page pairs and one repeated label.
    rows = ({0,1},{0,1,2},{2,3},{3,0})
    row_edges = ((0,1),(1,2),(2,3))
    counted = []
    for copies in (1,2):
        inc = {}
        bases = {}
        for i,A in enumerate(rows):
            for z in A:
                for c in range(copies):
                    inc[edge(c*4+i,8+z)] = (i,z)
        for i,j in row_edges:
            for c in range(copies):
                bases[edge(4*c+i,4*(copies-1-c)+j)] = (i,j)
        g = clean(frozenset(inc) | frozenset(bases))
        need(all(1 <= len(book) <= 2 for book in pages(g).values()), "example")
        # Given incidence deletions, keep all bases whose residual counts
        # are permitted. Deleting other bases can never restore any page.
        stats = [len(g),len(g)]
        cases = 0
        for deleted in subsets(set(g) & set(inc)):
            marked = {inc[e] for e in deleted}
            stage = pages(g-deleted)
            by_size = {len(rows[i] & rows[j]): [] for i,j in row_edges}
            for i,j in row_edges:
                labels = rows[i] & rows[j]
                hit = any((i,z) in marked or (j,z) in marked for z in labels)
                indices = [e for e in bases if bases[e] == (i,j)]
                if len(labels)==2 and not hit:
                    need(all(len(stage[e])==2 for e in indices), "unhit")
                if len(labels)==1 and hit:
                    need(any(not stage[e] for e in indices), "lone page")
                by_size[len(labels)].append(hit)
            for strong in (0,1):
                forced = {e for e in bases if len(stage[e])==2 or
                          (strong and not stage[e])}
                last = g-deleted-forced
                if strong:
                    last = clean(last)
                need(all(strong <= len(book) <= 1 for book in pages(last).values()),
                     "cleanup")
                cost = len(g)-len(last)
                lower = (len(marked)+copies*by_size[2].count(False)
                         +strong*by_size[1].count(True))
                need(cost >= lower, "projected cost", strong)
                stats[strong] = min(stats[strong],cost)
            cases += 1
        counted.append((copies,len(g),cases,*stats))
    print("Row tests. Copies, edges, incidence choices, weak and strong minima", counted)


def intervals():
    # Directly enumerate small class-size assignments and recount all pages.
    count = repaired = 0
    for g in subsets(combinations(range(5),2)):
        if not g:
            continue
        tab = pages(g)
        if not all(tab.values()):
            continue
        r = 1+max(map(len,tab.values()))
        for h in (1,2,3):
            D = (r+h-1)//(r-1)
            for d in {1,D}:
                for extra in range(6):
                    if d > 1 and extra and d == D:
                        continue
                    edges = total = 0
                    for extended in combinations(range(5),extra):
                        groups = [[5*i+j for j in range(d+(i in extended))]
                                  for i in range(5)]
                        lifts = frozenset(edge(x,y) for i,j in g
                                          for x in groups[i] for y in groups[j])
                        pages0 = pages(lifts)
                        bad = {e for e in lifts if len(pages0[e]) >= r+h}
                        if 5*d+extra <= 5*D:
                            need(not bad,"full duplication")
                        after = clean(lifts-bad)
                        need(all(1<=len(book)<r+h for book in pages(after).values()),
                             "after repair")
                        need(len(lifts-after) <= len(bad)*(1+4*(r-1)),
                             "cost of repair")
                        edges += len(lifts)
                        total += 1
                        count += 1
                        repaired += bool(bad)
                    theta = Q(extra,5)
                    need(Q(edges,total*len(g)) == (d+theta)**2-theta*(1-theta)/4,
                         "lifts")
    need(repaired>0,"overload should be tested")
    print("Duplication tests. Assignments, repairs", count, repaired)


if __name__ == "__main__":
    round_audit()
    marking_audit()
    arc_audit()
    example_checks()
    intervals()
    print("All finite checks passed. The asymptotic proofs are separate.")
