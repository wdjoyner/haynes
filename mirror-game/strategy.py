"""Exact scan experiments for The Mirror Correspondence Game. Python 3.9+."""
from collections import defaultdict
from fractions import Fraction
from functools import lru_cache
from itertools import combinations
from math import comb
from audit import I, cards, inspect, proves

moves = (*I, 'mirror')
deck = [('Sum', n) for n in range(-8, 9)] + [
    ('Step', n) for n in range(1, 9)] + [('Cross', n) for n in I]


def board(f, n):
    return frozenset((x, y) for x in I for y in I if
                     {'Sum': x+y == n, 'Step': abs(x-y) == n,
                      'Cross': n in (x, y)}[f])


boards = [board(*c) for c in deck]
assert len(set(boards)) == 36
answers = [{m: tuple(sorted(y for x, y in B if
                           (x == y if m == 'mirror' else x == m)))
            for m in moves} for B in boards]
start = tuple(range(len(deck)))


def split(S, m):
    groups = defaultdict(list)
    for i in S:
        groups[answers[i][m]].append(i)
    return {a: tuple(g) for a, g in groups.items()}


def options(S, mean):
    for m in moves:
        groups = split(S, m)
        if len(groups) > 1:
            children = [solve(g, mean)[0] for g in groups.values()]
            yield (len(S)+sum(children) if mean else 1+max(children)), m


@lru_cache(None)
def solve(S, mean=False):
    """Return optimal worst depth or total path length, and first move."""
    if len(S) == 1:
        return 0, None
    return min(options(S, mean), key=lambda pair: pair[0])


def play(i, mean=False):
    S = start
    path = []
    while len(S) > 1:
        _, m = solve(S, mean)
        path.append(m)
        S = split(S, m)[answers[i][m]]
    assert S == (i,)
    return path


def blind(i, seeded):
    H = inspect(i)[0]
    K = set()
    if seeded:
        K.add(tuple(sorted(map(int, cards[i][3].split()[0].split(',')))))
    scans = [{z for z in H if m in z} for m in I]+[{z for z in H if z[0]==z[1]}]
    return sum(Fraction(sum(not proves(i, K.union(*C))
                            for C in combinations(scans, k)), comb(12, k))
               for k in range(12))


if __name__ == '__main__':
    print('Worst depths and total path lengths by first move')
    for mean in (False, True):
        print(list(options(start, mean)))
        depths = [len(play(i, mean)) for i in start]
        assert (sum if mean else max)(depths) == solve(start, mean)[0]
        print('worst', max(depths), 'mean', Fraction(sum(depths), 36))
    for i in start:
        print(deck[i], play(i, True))
    print('Blind scan means, blank and seeded')
    for i in range(16):
        print(i+1, blind(i, False), blind(i, True))
    assert [v for v, _ in options(start, False)] == [2,2,2,2,3,3,3,2,2,2,2,3]
    assert [v for v, _ in options(start, True)] == [71,68,68,67,68,68,68,67,68,68,71,75]
    # Verify the hand strategy in the rulebook independently of tie breaking.
    for m in (-2,2):
        for answer, group in split(start, m).items():
            if len(group) == 1:
                continue
            follow = (-5 if answer else 3) * (1 if m == -2 else -1)
            assert all(len(g) == 1 for g in split(group, follow).values())
