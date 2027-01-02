"""Apply the same exact square test to surviving supports of every size."""
from itertools import combinations
from collections import Counter
import json

from five import ALL, HERE, OMIT, baseline, blob, narrow, reuse, run


def sweep():
    old = baseline()
    saved = json.loads((HERE / "five.json").read_text(encoding="utf-8"))
    assert json.loads(json.dumps(run())) == saved

    def previous(S):
        pairs = reuse.sums(S)
        return (len(S) > 4 and reuse.previous(S, pairs)
                and not any(reuse.valid(t, pairs) for t in old["required_unique_pairs"]))

    rows, survivors, deleted = [], [], []
    for prior in old["counts"]:
        n = prior["size"]
        opens = [S for S in combinations(ALL, n) if previous(S)]
        assert len(opens) == prior["open"]
        if n == 5:
            assert [list(S) for S in opens] == old["remaining_five_sets"]
        c = Counter()
        for S in opens:
            miss = next((m for m in OMIT if set(m).isdisjoint(S)), None)
            if miss:
                c["broad"] += 1
                continue
            active, _ = narrow(S)
            absent = set(S) - {t for t, i in active}
            if absent:
                # Hexadecimal support mask and smallest missing weight.
                deleted.append(f"{sum(1 << t for t in S):04x}/{min(absent):x}")
                c["direct"] += 1
            else:
                survivors.append(S)
                c["remaining"] += 1
        rows.append(dict(size=n, previous=len(opens), broad=c["broad"],
                         direct=c["direct"], remaining=c["remaining"]))
    assert sum(v["previous"] for v in rows) == old["still_open"] == 8289
    assert all(len(S) >= 6 for S in survivors)
    return dict(blob=blob, counts=rows, direct_witnesses=deleted, remaining=survivors)


if __name__ == "__main__":
    print(json.dumps(sweep(), separators=(",", ":")))