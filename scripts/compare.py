"""Offline blind comparison. No model calls. Run prepare before collecting votes."""
import argparse
from collections import Counter
import json
from pathlib import Path
import random

ROOT = Path(__file__).resolve().parents[1]
ARMS = ("standard", "simple", "incursion")
METRICS = ("originality", "usefulness", "coherence", "surprise", "feasibility")


def require(condition, message):
    if not condition:
        raise ValueError(message)


def read(path):
    require(path.stat().st_size <= 65536, "oversized input")
    return json.loads(path.read_text(encoding="utf-8-sig"))


def save(path, value):
    with path.open("x", encoding="utf8", newline="\n") as stream:
        json.dump(value, stream, ensure_ascii=False, indent=2)
        stream.write("\n")


def prepare(folder):
    prompts = (ROOT / "tests/briefs.txt").read_text(encoding="utf8").splitlines()
    answers = {arm: read(folder / (arm + ".json")) for arm in ARMS}
    for items in answers.values():
        require(isinstance(items, list) and len(items) == len(prompts), "missing response")
        for item in items:
            require(isinstance(item, str) and item.strip(), "invalid response")
            require("incursion" not in item.lower(), "attribution leak")
    rng = random.SystemRandom()
    keys = [[], []]
    packets = [[], []]
    for i, prompt in enumerate(prompts):
        first = rng.sample(ARMS, 3)
        shift = rng.choice((1, 2))
        for j, order in enumerate((first, first[shift:] + first[:shift])):
            keys[j].append(order)
            packets[j].append(dict(prompt=prompt, **{
                label: answers[arm][i] for label, arm in zip("ABC", order)
            }))
    for j in range(2):
        save(folder / f"packet{j}.json", packets[j])
    save(folder / "key.json", keys)


def score(folder):
    keys = read(folder / "key.json")
    votes = [read(folder / f"votes{j}.json") for j in range(2)]
    prompts = (ROOT / "tests/briefs.txt").read_text(encoding="utf8").splitlines()
    n = len(prompts)
    answers = {arm: read(folder / (arm + ".json")) for arm in ARMS}
    packets = [read(folder / f"packet{j}.json") for j in range(2)]
    require(all(len(a) == n for a in [*answers.values(), *packets]), "incomplete packet")
    require(len(keys) == 2 and all(len(v) == n for v in votes + keys), "incomplete ballots")
    wins = Counter()
    totals = {arm: [0] * len(METRICS) for arm in ARMS}
    for i in range(n):
        winners = []
        for j in range(2):
            order = keys[j][i]
            require(sorted(order) == sorted(ARMS), "bad key")
            expected = dict(prompt=prompts[i], **{
                label: answers[arm][i] for label, arm in zip("ABC", order)
            })
            require(packets[j][i] == expected, "packet does not match key")
            ballot = votes[j][i]
            require(set(ballot) == {"A", "B", "C", "pick"}, "missing score")
            require(ballot["pick"] in list("ABC"), "invalid preference")
            for letter, arm in zip("ABC", order):
                marks = ballot[letter]
                require(len(marks) == len(METRICS) and
                        all(type(x) is int and 1 <= x <= 5 for x in marks), "invalid score")
                for k, value in enumerate(marks):
                    totals[arm][k] += value
                if letter == ballot["pick"]:
                    wins[arm] += 1
                    winners.append(arm)
        print(i + 1, *winners)
    print("arm votes", *METRICS)
    for arm in ARMS:
        print(arm, wins[arm], *(f"{x / (2*n):.2f}" for x in totals[arm]))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=["prepare", "score"])
    parser.add_argument("folder", type=Path)
    args = parser.parse_args()
    (prepare if args.action == "prepare" else score)(args.folder)
