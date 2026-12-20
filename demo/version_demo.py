"""Prompt version check reference demo.

Plain Python, no external packages, no network calls.
Every run below is invented for illustration.
This runs no evaluation and produces no score.
"""

KNOWN_DATASETS = {"bias probe set", "support reply set", "summary set"}
CURRENT_VERSION = "v3"

SAMPLE_RUNS = [
    {"id": "run 1", "dataset": "bias probe set", "version": "v3"},
    {"id": "run 2", "dataset": "support reply set", "version": "v2"},
    {"id": "run 3", "dataset": "summary set", "version": "v3"},
    {"id": "run 4", "dataset": "bias probe set", "version": "v1"},
    {"id": "run 5", "dataset": "support reply set", "version": "v3"},
    {"id": "run 6", "dataset": "summary set", "version": "v2"},
    {"id": "run 6", "dataset": "summary set", "version": "v3"},
    {"id": "", "dataset": "bias probe set", "version": "v3"},
    {"id": "run 7", "dataset": "random set", "version": "v3"},
    {"id": "run 8", "dataset": "bias probe set", "version": None},
]


def check_runs(runs):
    accepted = []
    rejections = []
    seen_ids = set()
    current = []
    older = []

    for item in runs:
        item_id = item.get("id", "")
        if not item_id:
            rejections.append("missing identifier")
            continue
        if item_id in seen_ids:
            rejections.append("duplicate item")
            continue
        if item.get("dataset", "") not in KNOWN_DATASETS:
            rejections.append("unknown dataset")
            continue
        if item.get("version") is None:
            rejections.append("missing version")
            continue
        seen_ids.add(item_id)
        accepted.append(item)
        if item["version"] == CURRENT_VERSION:
            current.append(item_id)
        else:
            older.append(item_id)

    return {
        "received": len(runs),
        "accepted": len(accepted),
        "rejections": sorted(rejections),
        "current": current,
        "older": older,
        "evaluations_run": 0,
    }


def main():
    result = check_runs(SAMPLE_RUNS)

    print("Prompt version check reference demo")
    print("All sample runs are invented.")
    print(f"Runs received: {result['received']}")
    print(f"Runs accepted: {result['accepted']}")
    print(f"Rejection reasons: {', '.join(result['rejections'])}")
    print(f"Current version: {', '.join(result['current'])}")
    print(f"Older version: {', '.join(result['older'])}")
    print(f"Evaluations run: {result['evaluations_run']}")

    assert result["received"] == 10
    assert result["accepted"] == 6
    assert result["rejections"] == [
        "duplicate item",
        "missing identifier",
        "missing version",
        "unknown dataset",
    ]
    assert result["current"] == ["run 1", "run 3", "run 5"]
    assert result["older"] == ["run 2", "run 4", "run 6"]
    assert result["evaluations_run"] == 0

    print("All checks passed.")


if __name__ == "__main__":
    main()
