"""Lower bounds for normal orders in the Fermat family."""
import json
from functools import lru_cache

assert __debug__
inf = 10**5
# Value and two derivatives in f1, holding f0 and the third coordinate fixed.
F = [(5, inf, inf), (4, 0, inf)] + [(3, 0, 0)] * 4


def prod(a, b):
    return tuple(min(a[k]+b[j-k] for k in range(j+1)) for j in range(3))


def add(seq):
    return tuple(map(min, zip(*seq)))


@lru_cache(None)
def power(j, quotient=False):
    # Remainder of t^j, or remainder of its quotient by f.
    if j < 6:
        return [(0, inf, inf) if j == r and not quotient else (inf,)*3
                for r in range(6)]
    options = [[prod(cost, a) for a in power(j-6+h, quotient)]
               for h, cost in enumerate(F)]
    if quotient:
        options.append(power(j-6))
    return [add(col) for col in zip(*options)]


def product(deg, j=0, quotient=False):
    terms = []
    for k in range(deg+1):
        c = (k, max(0, k-1), max(0, k-2)) if k else (0, inf, inf)
        terms.append([prod(c, a) for a in power(deg+j-k, quotient)])
    return [add(col) for col in zip(*terms)]


M = [product(12, j) for j in range(6)]
deriv = [[[M[j][r][h] for j in range(6)] for r in range(2, 6)] for h in range(3)]
orders = [3, 2, 1, 1, 0, 0]
for i in range(4):
    assert min(deriv[0][i])-2 >= orders[i]
    assert min(deriv[1][i])-1 >= orders[i]
    assert all(deriv[2][i][j]+orders[j] >= orders[i] for j in range(6))
    assert all(deriv[2][i][j] > 0 for j in range(i+1, 6))
quot = [min(a[0] for a in product(12, j, True)) for j in range(6)]
assert min(a+b for a,b in zip(quot,orders)) >= 4
costs = [a[0] for a in product(10)]
assert min(costs[:4]) >= 6
print(json.dumps(dict(input=deriv[0], first=deriv[1], second=deriv[2],
                      gains=orders, quotients=quot, output=costs), indent=2))
