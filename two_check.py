"""Independent finite tests of TWO.md using subgraph dynamic programming.

All labeled graphs through order six by default. Pass --seven to extend to 7.
The subgraph optima are computed without using the graph of triangles.
"""
import argparse
from itertools import combinations


def need(statement, *detail):
    if not statement:
        raise ArithmeticError(detail)


def special_masks(edges, n):
    def mask(vertices):
        return sum(1 << edges.index(e) for e in combinations(vertices, 2))

    tetra = [mask(v) for v in combinations(range(n), 4)]
    octa = []
    for vertices in combinations(range(n), 6):
        complete = mask(vertices)
        for t in combinations(tuple(combinations(vertices, 2)), 3):
            if len(set().union(*t)) == 6:
                octa.append(complete - sum(1 << edges.index(e) for e in t))
    return tetra, octa


def uncovered(g, masks):
    for block in masks:
        if g & block == block:
            g ^= block
    return g.bit_count()


def run(n):
    edges = list(combinations(range(n), 2))
    t_masks = [sum(1 << edges.index(e) for e in combinations(t, 2))
               for t in combinations(range(n), 3)]
    tetra, octa = special_masks(edges, n)
    best_weak = bytearray(1 << len(edges))
    best_strong = bytearray(len(best_weak))
    inputs = weak_ties = strong_ties = 0
    f3 = 0
    for g in range(1, len(best_weak)):
        count = g.bit_count()
        seen = twice = triple = 0
        for t in t_masks:
            if t & g != t:
                continue
            triple |= twice & t
            twice |= seen & t
            seen |= t

        # A feasible input for an output definition is its own optimum.
        # Otherwise, every proper subgraph misses at least one of its edges.
        if not twice:
            best_weak[g] = count
            if seen == g:
                best_strong[g] = count
                f3 = max(f3, count)
        if not best_strong[g]:
            sw = best_weak[g]
            ss = 0
            x = g
            while x:
                bit = x & -x
                x -= bit
                if best_weak[g-bit] > sw:
                    sw = best_weak[g-bit]
                if best_strong[g-bit] > ss:
                    ss = best_strong[g-bit]
            best_weak[g], best_strong[g] = sw, ss
        if seen != g or triple:
            continue
        inputs += 1
        f3 = max(f3, count)
        mw = uncovered(g, tetra)
        ms = uncovered(g, tetra + octa)
        one_page = (g ^ twice).bit_count()
        weak_gain = 3*best_weak[g] - 2*count
        strong_gain = 2*best_strong[g] - count
        need(11*(best_strong[g]-(count-ms)//2) >= 6*ms, "6/11 retention",n,g)
        need(4*strong_gain >= one_page, "boundary margin",n,g)
        need(46*weak_gain >= mw, "weak margin", n, g)
        need(200*strong_gain >= 4*ms + 3*one_page, "strong margin", n, g)
        need((weak_gain == 0) == (mw == 0), "weak equality", n, g)
        need((strong_gain == 0) == (ms == 0), "strong equality", n, g)
        weak_ties += weak_gain == 0
        strong_ties += strong_gain == 0
    f2 = best_strong[-1]
    need(f3 <= 2*f2 and (f3 == 2*f2) == (n in (4, 6)), "extrema")
    if n >= 7:
        need(9*f3 <= 17*f2, "comparison")
    print("Order, inputs, weak and strong equalities, F2, F3",
          n, inputs, weak_ties, strong_ties, f2, f3)
    return inputs


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--seven", action="store_true")
    args = parser.parse_args()
    print("Total admissible labeled inputs", sum(run(n) for n in range(3, 7+args.seven)))
