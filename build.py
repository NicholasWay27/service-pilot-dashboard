"""Generate a balanced, synthetic 2x2 pilot and export aggregate views only."""
from itertools import product
import json
import math
from pathlib import Path
import random
from statistics import mean, variance

ROOT = Path(__file__).resolve().parent
ARMS = list(product([0, 1], repeat=2))
EFFECTS = {"Coaching": [-.5, -.5, .5, .5], "Script": [-.5, .5, -.5, .5],
           "Interaction": [1, -1, -1, 1]}


def simulate(seed=580):
    rng = random.Random(seed)
    assignments = ARMS * 40
    rng.shuffle(assignments)
    for arm in assignments:
        coached, script = arm
        baseline = rng.gauss(72, 7)
        observations = []
        for week in range(1, 7):
            for queue in ("Billing", "Orders"):
                billing = queue == "Billing"
                expected = (baseline - 4*billing + .25*week + coached*(4 + .5*week)
                            + script*(4 if billing else -1) - coached*script)
                for _ in range(10):
                    score = max(0, min(100, round(rng.gauss(expected, 12))))
                    observations.append((queue, week, score))
        yield arm, observations


def contrast(groups, weights):
    # Independent randomized units are agents. Each contributes one mean.
    estimate = sum(w * mean(x) for w, x in zip(weights, groups))
    se = math.sqrt(sum(w*w*variance(x)/len(x) for w, x in zip(weights, groups)))
    return [round(v, 2) for v in (estimate, estimate - 1.96*se, estimate + 1.96*se)]


def summarize(agents, queue, weeks):
    cells = {k: [] for k in ARMS}
    calls = 0
    for arm, records in agents:
        scores = [s for q, week, s in records if week <= weeks and queue in ("All", q)]
        cells[arm].append(mean(scores))
        calls += len(scores)
    groups = list(cells.values())
    if [len(g) for g in groups] != [40]*4:
        raise ValueError("Expected a balanced design")
    return {"agents": len(agents), "calls": calls,
            "means": [round(mean(g), 2) for g in groups],
            "effects": {key: contrast(groups, weights) for key, weights in EFFECTS.items()}}


def generate():
    agents = list(simulate())
    return {f"{q}-{w}": summarize(agents, q, w)
            for q in ("All", "Billing", "Orders") for w in (2, 4, 6)}


def render(views):
    template = (ROOT/"template.html").read_text(encoding="utf-8")
    return template.replace("__VIEWS__", json.dumps(views, separators=(",", ":")))


if __name__ == "__main__":
    views = generate()
    (ROOT/"dashboard.html").write_text(render(views), encoding="utf8", newline="\n")
    print(views["All-6"])
