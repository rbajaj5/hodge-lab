"""Count exact supports ruled out by the verified block tests, disjointly."""

import hashlib
from itertools import combinations, combinations_with_replacement
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
PREVIOUS = HERE.parent / "klein-septic-20261230"


def read(name, folder=HERE):
    return json.loads((folder / (name + ".json")).read_text(encoding="utf-8"))


def run():
    pure = read("pure", PREVIOUS)
    assert sorted(v["t"] for v in pure["characters"]) == list(range(14))
    for case in pure["characters"]:
        for block in case.get("tests", case.get("left", []) + case.get("right", [])):
            q = block["macaulay"][-1]
            assert q["rank"] == q["rows"]
    h, o, m, z, c, r = [
        read(name)
        for name in (
            "hessian",
            "opposite",
            "triples",
            "zero_block",
            "cubic",
            "check_reverse",
        )
    ]
    assert all(
        v["blob"] == "f80ebc9fff5245ba258e6cd9fa1f601060ffc616" for v in (h, o, m, z, r)
    )
    assert pure["upstream"] == c["upstream"]
    isolated = set(q["weight"] for q in h["tests"])
    double = set(q["t"] for q in o["opposite"])
    ends = set(q["t"] for q in o["off_diagonal"])
    assert ends == {1, 9, 11} and isolated == set(range(14)) - ends - {0}
    assert double == {2, 4, 6, 7, 8, 10, 12}
    midpoint = [
        (*test["endpoints"], probe["t"])
        for test in m["midpoint_tests"]
        for probe in test["checks"]
    ]
    assert len(midpoint) == 6
    assert z["left"]["compatibility_rank"] == 84 and z["right"]["rank"] == 210
    assert all(v["rank"] == 35 for v in z["diagonal"])
    assert [v["t"] for v in c["direct"]] == [9, 11]
    assert all(v["spans"][-1]["rank_Q"] == 35 for v in c["direct"])
    comp = c["compatibility"]
    assert comp["rank_shared_Q"] == r["reverse_mod"]["tensor_rank"] == 1016
    assert (
        [q["rank_Q"] for q in comp["spans"]]
        == [q["rank"] for q in r["reverse_mod"]["spans"]]
        == [23, 69, 126]
    )

    def witness(S):
        if len(S) == 1:
            return "previous_pure", S
        # Alternative unordered contributors at 2t.
        alternatives = {
            t: [
                (a, b)
                for a, b in combinations_with_replacement(S, 2)
                if (a, b) != (t, t) and (a + b - 2 * t) % 14 == 0
            ]
            for t in S
        }
        for t in S:
            if t in isolated and not alternatives[t]:
                return "isolated", (t,)
        for t in S:
            u = (t + 7) % 14
            if t in double and alternatives[t] == [(u, u)]:
                return "opposite", (t, u)
        for a, b, t in midpoint:
            if (
                {a, b, t} <= set(S)
                and not alternatives[a]
                and not alternatives[b]
                and alternatives[t] == [(a, b)]
            ):
                return "midpoint", (a, b, t)
        if set(S) <= ends | {0}:
            return "four_weight_block", S
        return "open", ()

    digest = hashlib.sha256()
    counts = []
    residual = []
    for n in range(1, 15):
        row = dict(
            size=n,
            total=0,
            previous_pure=0,
            isolated=0,
            opposite=0,
            midpoint=0,
            four_weight_block=0,
            open=0,
        )
        for S in combinations(range(14), n):
            criterion, indices = witness(S)
            row[criterion] += 1
            row["total"] += 1
            digest.update((str((S, criterion, indices)) + "\n").encode("utf-8"))
            if n == 4 and criterion == "open":
                residual.append(S)
        row["excluded"] = row["total"] - row["open"]
        if n >= 2:
            check = o["combined_counts"][n - 2]
            assert (
                check["total"] == row["total"]
                and check["isolated"] == row["isolated"]
                and check["additional"] == row["opposite"]
            )
        counts.append(row)
    assert all(row["open"] == 0 for row in counts[:3])
    assert sum(row["total"] for row in counts) == 2**14 - 1
    return dict(
        upstream=c["upstream"],
        parent=c["parent"],
        counts=counts,
        mixed_excluded=sum(row["excluded"] for row in counts[1:]),
        still_open=sum(row["open"] for row in counts),
        remaining_four_sets=residual,
        witness_sha256=digest.hexdigest(),
    )


if __name__ == "__main__":
    assert __debug__
    print(json.dumps(run(), indent=2))
