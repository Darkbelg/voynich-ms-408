"""Read one frozen matched pair per group from CSV on stdin. Write exact results as JSON."""

import csv
from itertools import product
import json
import sys


FIELDS = ("state", "full", "layout", "common", "rare")
HEADER = ["group"] + [f"{name}_{slot}" for slot in "ab" for name in FIELDS]


def read_pairs(stream):
    rows = csv.reader(stream)
    if next(rows, None) != HEADER:
        raise ValueError(f"expected header {','.join(HEADER)}")
    pairs, abstentions, seen = {}, {}, set()
    for line, row in enumerate(rows, 2):
        if len(row) != len(HEADER) or not row[0].strip():
            raise ValueError(f"line {line}: expected a group and ten calls")
        group, *calls = row
        if group in seen or group != group.strip():
            raise ValueError(f"line {line}: repeated or untrimmed group")
        seen.add(group)
        if any(value not in ("0", "1", "?") for value in calls):
            raise ValueError(f"line {line}: expected 0, 1 or ?")
        if "?" in calls:
            abstentions[group] = [key for key, value in zip(HEADER[1:], calls) if value == "?"]
            continue
        if calls[2] != calls[7]:
            raise ValueError(f"line {line}: layout forecasts differ within a matched pair")
        pairs[group] = tuple(map(int, calls))
    if len(pairs) > 14:
        raise ValueError("more than 14 scored groups exceeds the reserve design")
    return pairs, abstentions


def assignments(calls):
    # Aggregate sufficient statistics. Every forecast travels with its writing record.
    a, b = calls[:5], calls[5:]
    return tuple(
        tuple(int(a[0] == x) + int(b[0] == y) for x, y in zip(left[1:], right[1:]))
        for left, right in ((a, b), (b, a))
    )


def gains(totals):
    full, layout, common, rare = totals
    rival = max(layout, common)
    return full - rival, rare - rival


def evaluate(pairs, abstentions):
    n = len(pairs)
    report = dict(selected=n + len(abstentions), scored=n, abstentions=abstentions)
    if not n:
        return dict(report, status="no scorable comparisons", assignments=0,
                    informative=dict(full=0, rare=0), tail=None, gain=None)
    choices = [assignments(calls) for calls in pairs.values()]
    totals = tuple(map(sum, zip(*(pair[0] for pair in choices))))
    denom = 2 * n
    observed = gains(totals)
    distribution = [[], []]
    for arrangement in product(*choices):
        scores = gains(tuple(map(sum, zip(*arrangement))))
        for values, score in zip(distribution, scores):
            values.append(score)
    report.update(
        status="scored", assignments=2**n,
        accuracy={key: count / denom for key, count in zip(FIELDS[1:], totals)},
        discordant_states=sum(calls[0] != calls[5] for calls in pairs.values()),
        informative={key: sum(a[i] != b[i] for a, b in choices)
                     for i, key in enumerate(FIELDS[1:])},
    )
    for k, key in enumerate(("full", "rare")):
        values, score = distribution[k], observed[k]
        inclusive = sum(v >= score for v in values)
        omitted = {}
        for group, (identity, _) in zip(pairs, choices):
            remaining = tuple(x - y for x, y in zip(totals, identity))
            omitted[group] = gains(remaining)[k] / (denom - 2) if n > 1 else None
        report[key] = dict(
            gain=score / denom, tied=values.count(score), at_least=inclusive,
            tail=inclusive / len(values), leave_one_out_gain=omitted,
            positive_after_each_drop=n > 1 and all(v > 0 for v in omitted.values()),
            five_informative=report["informative"][key] >= 5,
        )
    return report


if __name__ == "__main__":
    try:
        print(json.dumps(evaluate(*read_pairs(sys.stdin)), indent=2))
    except (ValueError, csv.Error) as error:
        sys.exit(str(error))
