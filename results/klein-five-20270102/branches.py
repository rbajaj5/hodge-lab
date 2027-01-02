"""Branch once on a nonzero coordinate of the smallest surviving weight block."""
from collections import Counter
import json

from five import HERE, block, blob, initial
from pairs import products


def reduce(S, active, assume=None):
    active = active.copy()
    zero, steps = set(), []
    while True:
        for t in range(7):
            H = block(t)[0]
            indices = tuple(j for j, (a, b, _) in enumerate(H)
                            if a in active and b in active and (a, b) not in zero)
            for a, b in products(t, indices):
                zero.update([(a, b), (b, a)])
        kill = []
        for a in sorted(active):
            if (a, assume) in zero:
                kill.append((a, -1))
                continue
            if (a, a) in zero:
                kill.append((a, a[0]))
                continue
            for t in S:
                if t == a[0] or (t + a[0]) % 2:
                    continue
                if all((a, b) in zero for b in active if b[0] == t):
                    kill.append((a, t))
                    break
        if not kill:
            return active, steps
        steps.append(kill)
        active.difference_update(a for a, _ in kill)
        missing = sorted(set(S) - {t for t, _ in active})
        if missing or (assume and assume not in active):
            return active, steps



def split(S):
    active, rounds = reduce(S, initial(S))
    sizes = Counter(t for t, i in active)
    assert set(sizes) == set(S)
    t = min(S, key=lambda t: (sizes[t], t))
    branches = []
    for a in sorted(c for c in active if c[0] == t):
        final, steps = reduce(S, active, a)
        missing = sorted(set(S) - {t for t, i in final})
        branches.append(dict(nonzero=a, removed=steps, missing=missing, conflict=a not in final))
        if not missing and a in final:
            return dict(support=S, initial=rounds, branches=branches, excluded=False)
    assert len(branches) == sizes[t]
    return dict(support=S, initial=rounds, branches=branches, excluded=True)


def run():
    old = json.loads((HERE / "pairs.json").read_text(encoding="utf-8"))
    assert old["blob"] == blob and len(old["remaining"]) == 305
    tested, remaining = [], []
    for S in old["remaining"]:
        tested.append(split(S))
        if not tested[-1]["excluded"]:
            remaining.append(S)
    return dict(blob=blob, tests=tested, remaining=remaining,
                counts=dict(sorted(Counter(map(len, remaining)).items())))


if __name__ == "__main__":
    print(json.dumps(run(), separators=(",", ":")))