"""Reuse just the 17 decisive mixed_four.json blocks. No matrix construction."""
import hashlib
from itertools import combinations, combinations_with_replacement
import json
from pathlib import Path

import mixed

HERE = Path(__file__).resolve().parent


def sums(S):
    out = [[] for _ in range(14)]
    for i,j in combinations_with_replacement(S,2):
        out[(i+j)%14].append((i,j))
    return out


def previous(S, pairs):
    # Independent test of membership in the original residual set.
    if set(S) <= {0,1,9,11}:
        return False
    for t in S:
        if t in (0,1,9,11):
            continue
        extra = [v for v in pairs[2*t%14] if v != (t,t)]
        if not extra:
            return False
        if len(extra) == 1:
            a,b = extra[0]
            if t in (2,4,6,7,8,10,12) and a == b == (t+7)%14:
                return False
            if (a < b and {a,b} <= {1,9,11}
                    and pairs[2*a%14] == [(a,a)] and pairs[2*b%14] == [(b,b)]):
                return False
    return True


def requirements(record):
    block = record["blocks"][-1]
    weights = block["weights"]
    last = block["tests"][-1]
    assert record["excluded"] and block["excluded"]
    assert last["rank"] == last["cols"] > 0
    assert len(weights) == len(set(weights)) == len(last["degree"])
    assert all(d > 0 for d in last["degree"])
    needed = list(combinations(sorted(weights),2))
    if len(weights) == 2:
        a,b = weights
        assert block["output"] == (3+a+b)%14
        assert len(block["diagonal"]) == 2
        for w,flag in zip(weights,block["diagonal"]):
            if flag:
                assert w in (1,9,11)
                needed.append((w,w))
        if "self_output" in block:
            assert block["self_output"] == (3+2*a)%14
            assert block["self_quadrics"] == 3 and (a,a) in needed
    else:
        assert len(weights) == 3 and "diagonal" not in block and "self_output" not in block
    return needed


def valid(needed,pairs):
    return all(pairs[(a+b)%14] == [(a,b)] for a,b in needed)


def run():
    old = mixed.read("mixed")
    assert json.loads(json.dumps(mixed.run())) == old
    four = mixed.read("mixed_four")
    assert four["prime"] == 1009 and four["blob"] == mixed.read("opposite")["blob"]
    records = four["results"]
    assert not four["remaining"] and len(records) == 17
    assert [v["support"] for v in records] == old["remaining_four_sets"]
    tests = [requirements(v) for v in records]
    assert all(valid(t,sums(v["support"])) for t,v in zip(tests,records))
    rows, new, open_five, old_four = [], [], [], []
    for prior in old["counts"]:
        n = prior["size"]
        before = after = 0
        for S in combinations(range(14),n):
            p = sums(S)
            if not previous(S,p):
                continue
            before += 1
            if n == 4:
                old_four.append(list(S))
                continue
            assert n > 4
            index = next((i for i,t in enumerate(tests) if valid(t,p)),None)
            if index is None:
                after += 1
                if n == 5:
                    open_five.append(S)
            else:
                # Second check by directly counting all unordered contributors.
                assert all(sum((i+j-a-b)%14 == 0 for i,j in
                               combinations_with_replacement(S,2)) == 1
                           and a in S and b in S for a,b in tests[index])
                new.append(dict(support=S,witness=index))
        assert before == prior["open"]
        rows.append(dict(size=n,total=prior["total"],open_after_four=before if n>4 else 0,
                         additional=before-after if n>4 else 0,
                         excluded=prior["total"]-after,open=after))
    assert old_four == old["remaining_four_sets"]
    assert sum(r["additional"] for r in rows) == len(new)
    assert len(open_five) == rows[4]["open"]
    return dict(upstream=old["upstream"],blob=four["blob"],prime=four["prime"],
                input_sha256={p: hashlib.sha256((HERE/p).read_bytes().replace(b"\r\n",b"\n")).hexdigest()
                              for p in ("mixed.json","mixed_four.json")},
                counts=rows,additional=len(new),still_open=sum(r["open"] for r in rows),
                required_unique_pairs=tests,new_witnesses=new,remaining_five_sets=open_five)


if __name__ == "__main__":
    assert __debug__
    print(json.dumps(run(),indent=2))
