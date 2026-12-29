"""Independent finite tests for NINTHS.md. Standard library only.

Run python -I -B ninths_check.py from the repository root.
"""
from fractions import Fraction as Q
from itertools import combinations, permutations
from math import comb
from pathlib import Path
from random import Random
import sys

sys.path.insert(0,str(Path(__file__).resolve().parent))
from rewire_check import edges, need, pages, triangle, vertices


def small_orders():
    # Build exactly the kept triangles and test all resulting pages.
    rows = (9,12,18,18,21,24,30,36,45,45,45)
    pairs = list(combinations(range(1,7),2))
    sets = {11:[12,34,15,36],12:[12,34,56],13:[12,34],14:[12]}
    for n,goal in enumerate(rows,7):
        if n == 7:
            faces = [(0,i,i+1) for i in [1,3,5]]
        elif n <= 10:
            grid = [(i,i+1,i+2) for i in (0,3,6)] + [(i,i+3,i+6) for i in range(3)]
            faces = [t for t in grid if max(t) < n]
        else:
            lost = [divmod(p,10) for p in sets.get(n,[])]
            faces = [tuple(pairs.index(v) for v in group)
                     for group in combinations(pairs,3)
                     if len(set().union(*group)) == 6 and not set(group) & set(lost)]
        G = set().union(*(triangle(*t) for t in faces))
        need(len(vertices(G)) <= n and len(G) == goal, n, G)
        need(all(len(v)==1 for v in pages(G).values()), "page", n)
        need(68*goal > 9*n*(n+2), "small order margin",n)
    print("Explicit lower bounds, orders 7..17", *rows)


def expected_special(n, k, octa):
    """Exact mean on each special block by counting all hit multiplicities."""
    t = 6 if octa else 4
    m = 12 if octa else 6
    den = comb(n,t)
    base = Q(comb(n-k,t) + k*comb(n-k,t-1), 2*den)
    hit_y_no_x = Q(comb(n-k,t)-comb(n-2*k,t),den)
    bonus = hit_y_no_x*Q(3,m)
    # Of the 15 possible pairs of two hits, 12 are adjacent.
    if octa:
        bonus += Q(comb(k,2)*comb(n-k,4),5*den)
    return base+bonus


def margins():
    p = Q(1,36)
    target = Q(9,17)
    a = Q(6,7)*Q(4,7) + Q(1,7)*Q(1,2)
    d = Q(1,7)*Q(1,8)
    need(a == Q(55,98) and d == Q(1,56))
    need(a*(1-2*p) > target and d*(1-3*p) > a*p)
    need((6-6*p)/11 > target)
    need(11*a+4*d == 6+Q(12,49))
    need(min(6*x-15*x*x for x in (Q(1,70), Q(1,17))) > Q(4,49))
    need(Q(3,2)*p-Q(63,4)*p*p == Q(17,576) > target-Q(1,2))
    need(Q(63,4)*(p*(1-p)-Q(1,148)) >= 15*p/2)
    minima = [(Q(1),None)]*2
    for n in range(18,5001):
        m,r = divmod(n,36)
        dist = [(k,Q(w,36)) for k,w in [(m,36-r),(m+1,r)] if w]
        need(sum(k*w for k,w in dist)==n*p)
        b = sum(k*(k-1)*w for k,w in dist)/(n*(n-1))
        for k,w in dist:
            need(2*k <= n)
            if k:
                need(Q(1,70) <= Q(k,n-k) <= Q(1,17))
                need(1-Q(comb(n-2*k,6),comb(n-k,6)) >= Q(4,49))
        for i,inc in enumerate((2*p-12*b-6*p/(n-1),
                                3*p/2-63*b/4-15*p/(2*(n-1)))):
            val = sum(w*expected_special(n,k,i) for k,w in dist)
            need(val >= Q(1,2)+inc >= target,n,i,val)
            minima[i] = min(minima[i],(val,n))
    print("Exact special minima, orders 18..5000",minima)
    print("Ordinary margins in S and D",a*(1-2*p)-target,d*(1-3*p)-a*p)


def blocks(G):
    P = pages(G)
    # Drop every zero-page edge. All intact triangles are unchanged.
    live = {e for e in G if P[e]}
    while live:
        part = set()
        queue = [min(live)]
        while queue:
            e = queue.pop()
            if e not in live:
                continue
            live.remove(e)
            part.add(e)
            for x in P[e]:
                queue.extend(triangle(*e,x))
        yield part


def tag(B):
    # Test the missing edges, not just the degree sequence.
    V = vertices(B)
    holes = set(combinations(sorted(V),2))-B
    if len(V)==4 and not holes:
        return "K"
    if len(V)==6:
        if len(holes)==3 and len(vertices(holes))==6:
            return "O"
        if len(holes)==4 and any(len(vertices(holes-{e}))==6 for e in holes):
            return "J"
    return "-"


def optima(G):
    """Literal search among edge-disjoint triangles, testing actual pages."""
    faces = [triangle(*t) for t in combinations(sorted(vertices(G)),3)
             if triangle(*t) <= G]
    need(len(faces)<24, "test too large")
    for j in range(len(G)//3,0,-1):
        found = []
        for choices in combinations(faces,j):
            H = set().union(*choices)
            if len(H)==3*j and all(len(w)==1 for w in pages(H).values()):
                found.append(H)
        if found:
            return found
    raise ArithmeticError("nonempty block without triangles")


def check_optimum(B, sols):
    m = len(B)
    d = sum(len(A)==1 for A in pages(B).values())
    retained = len(sols[0])
    kind = tag(B)
    if kind in ("K","O"):
        need(2*retained == m)
    elif kind=="J":
        need(retained == 6 and d == 4)
    else:
        need(7*retained >= 4*m and 8*retained >= 4*m+d)
    if kind != "-":
        for v in vertices(B):
            need(any(v in N and not set(e)<=vertices(H)
                     for e,N in pages(B).items() for H in sols), "pivot",kind,v)
    return retained


def exercise():
    J = edges([0,1],[2,3],[4,5])-{(0,2)}
    other = edges([0,6],[4,7],[8,9])-{(0,8)}
    glued = J|other
    need(len(list(blocks(glued)))==1)
    need(check_optimum(glued,optima(glued))==12)
    # Deleting 10 creates J. The pivot 0 can also occur in several blocks.
    unspecial = J | triangle(0,4,10)
    mixed = unspecial | edges([0,6],[28,7],[8,9]) | edges([0,11],[12,13],[14,15])
    mixed |= edges([0],[16],[17],[18])
    mixed |= edges([0,11],[19,20],[21,22])
    mixed |= edges([0,23],[24,25],[26,27])-{(0,24)}
    need(all(1<=len(A)<=2 for A in pages(mixed).values()))
    original = list(blocks(mixed))
    special = [B for B in original if tag(B) in ("O","K")]
    rest = mixed-set().union(*special)
    cache = {}

    def table(B):
        key = frozenset(B)
        if key not in cache:
            cache[key] = optima(B)
            check_optimum(B,cache[key])
        return cache[key]

    for B in original:
        table(B)
    rng = Random(1709)
    stats = [0]*6

    def trial(mapping):
        X,Y = set(mapping.values()),set(mapping)
        need(len(X)==len(Y) and not X&Y)
        L = list(blocks({e for e in rest if not set(e)&X}))
        kept = set()
        reservations = []
        expected = 0
        for B in special+L:
            kind = tag(B)
            V = vertices(B)
            hits = X&V
            if len(hits)>=2:
                if kind=="O" and len(hits)==2 and tuple(sorted(hits)) in B:
                    t = next(t for t in combinations(sorted(V-X),3) if triangle(*t)<=B)
                    kept |= triangle(*t)
                    expected += 3
                    stats[0] += 1
                continue
            if kind=="J" and B not in original:
                stats[1] += 1
            choices = table(B)
            expected += len(choices[0])
            if not hits and kind != "-" and Y&V:
                pivot = rng.choice(sorted(Y&V))
                opts = [(e,H) for e,N in sorted(pages(B).items()) if pivot in N
                        for H in choices if not set(e)<=vertices(H)]
                pair,H = rng.choice(opts)
                kept |= H
                reservations.append((mapping[pivot],*pair))
                expected += 3
                stats[2] += len(Y&V)>1
                stats[3] += kind=="J" and B not in original
            else:
                kept |= rng.choice([H for H in choices if not hits&vertices(H)])
        need(not X&vertices(kept))
        stats[4] += len(reservations)>len({x for x,a,b in reservations})
        for x,a,b in reservations:
            kept |= triangle(x,a,b)
        need(len(kept)==expected, "gain", mapping)
        need(all(len(A)==1 for A in pages(kept).values()), "pages",mapping)
        stats[5] += 1

    for u,v in permutations(range(29),2):
        trial({u:v})
    for k in range(2,15):
        for _ in range(100):
            L = rng.sample(range(29),2*k)
            trial(dict(zip(L[:k],L[k:])))
    need(all(stats), "unexercised case",stats)
    print("Distinct blocks checked",len(cache))
    print("Adjacent exclusions, new J, multiple pivots, new J reservations,",
          "shared apex cases, constructions",*stats)


if __name__=="__main__":
    small_orders()
    margins()
    exercise()
