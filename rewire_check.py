"""Independent finite tests for REWIRE.md with multiple intersecting blocks."""
from fractions import Fraction as Q
from itertools import combinations, permutations
from random import Random


def need(statement, *detail):
    if not statement:
        raise ArithmeticError(detail)


def edges(*parts):
    return {tuple(sorted((x, y))) for a, b in combinations(parts, 2)
            for x in a for y in b}


def triangle(a, b, c):
    return edges([a], [b], [c])


def pages(g):
    adj = {}
    for a, b in g:
        adj.setdefault(a, set()).add(b)
        adj.setdefault(b, set()).add(a)
    return {(a, b): adj[a] & adj[b] for a, b in g}


def vertices(g):
    return {v for e in g for v in e}


def optimum(block, avoid, rng):
    faces = [t for t in combinations(sorted(vertices(block) - avoid), 3)
             if triangle(*t) <= block]
    rng.shuffle(faces)
    target = len(block) // 6
    for pack in combinations(faces, target):
        g = set().union(*(triangle(*t) for t in pack))
        if len(g) == 3*target and all(len(p) == 1 for p in pages(g).values()):
            return g
    raise ArithmeticError("no local optimum")


def check(blocks, other, assignment, rng, stats):
    X = set(assignment.values())
    Y = set(assignment)
    need(not X & Y and len(X) == len(Y), "disjoint")
    # Use a fixed packing for the additional one-page graph.
    final = {e for e, p in pages(other).items() if not (set(e) | p) & X}
    need(all(len(p) == 1 for p in pages(final).values()))
    expected = len(final)
    reserved = []
    for block in blocks:
        vtx = vertices(block)
        avoided = X & vtx
        if len(avoided) >= 2:
            stats[0] += 1
            continue
        if avoided:
            stats[1] += 1
        expected += len(block)//2
        if not avoided and len(vtx & Y) == 1:
            v, = vtx & Y
            choices = [e for e, p in pages(block).items() if v in p]
            e = rng.choice(sorted(choices))
            avoided = {rng.choice(e)}
            reserved.append((assignment[v], *e))
            expected += 3
        final |= optimum(block, avoided, rng)
    need(not vertices(final) & X)
    stats[2] += len(reserved)
    stats[3] += len(reserved) > len({x for x, _, _ in reserved})
    for x, a, b in reserved:
        need(not final & triangle(x, a, b))
        final |= triangle(x, a, b)
    need(len(final) == expected, "size")
    need(all(len(p) == 1 for p in pages(final).values()), "page", assignment)
    stats[4] += 1


def examples():
    # The first three octahedra have the same pair of opposite vertices.
    blocks = [edges([0, 1], [i, i+1], [i+2, i+3]) for i in [2, 6, 10]]
    blocks += [edges([0], [14], [15], [16]), edges([6], [17], [18], [19])]
    other = triangle(0, 20, 21) | triangle(20, 22, 23)
    other |= triangle(7, 24, 25) | triangle(25, 26, 27)
    g = set().union(other, *blocks)
    need(len(g) == len(other) + sum(map(len, blocks)))
    need(all(len(p) == (1 if e in other else 2) for e, p in pages(g).items()))
    rng = Random(600)
    stats = [0]*5
    for v, x in permutations(range(28), 2):
        check(blocks, other, {v:x}, rng, stats)
    for k in range(2, 15):
        for _ in range(100):
            sample = rng.sample(range(28), 2*k)
            check(blocks, other, dict(zip(sample[:k], sample[k:])), rng, stats)
    need(all(stats), "untested branch")
    print("Discards, single exclusions, additions, shared apex cases, tests", *stats)


def bounds():
    p = Q(1, 210)
    a = Q(20, 19)*p*p
    b = Q(1, 198)
    vals = [Q(3, 2)*p*Q(14, 19) - Q(15, 2)*a - b,
            Q(51, 100)*(1-2*p-a) - Q(1, 2) - b,
            Q(3, 400)*(1-3*p) - Q(51, 100)*p]
    need(min(vals) > 0 and Q(4, 210) <= Q(1, 19))
    need(19*21//4 == 99 and Q(99, 198) == Q(1, 2))
    print("Exact margins and deficit coefficient", *vals)
    for n in range(20, 4001):
        lo, rem = divmod(n, 210)
        dist = [(lo, Q(210-rem, 210)), (lo+1, Q(rem, 210))]
        need(sum(k*r for k,r in dist) == n*p)
        need(sum(k*(k-1)*r for k,r in dist) <= n*(n-1)*a)
        need(all(Q(2*k-1, n-1) <= Q(1, 19) for k,r in dist if r and k))


if __name__ == "__main__":
    bounds()
    examples()
