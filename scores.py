import json
import os

SCORES_PATH = os.path.join(os.path.dirname(__file__), "scores.json")


def _load_scores(path):
    try:
        with open(path) as f:
            return json.load(f)
    except (OSError, json.JSONDecodeError):
        return []


def record_score(name, points, path=None):
    if path is None:
        path = SCORES_PATH

    entries = _load_scores(path)
    entries.append({"name": name, "points": points})

    with open(path, "w") as f:
        json.dump(entries, f, indent=2)


def top_scores(n=10, path=None):
    if path is None:
        path = SCORES_PATH

    entries = _load_scores(path)
    return sorted(entries, key=lambda entry: entry["points"], reverse=True)[:n]
