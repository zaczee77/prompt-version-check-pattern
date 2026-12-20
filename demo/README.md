# Demo: prompt version check

A small reference demo in plain Python. It needs no external packages, makes no network calls, and reads no file from disk. Every run in it is invented for illustration.

## How to run it

Run this command from the demo folder:

    python3 version_demo.py

## What it does

1. It receives 10 invented runs, each with an identifier, a dataset, and a stated prompt version.
2. Intake rejects a duplicate item, a missing identifier, an unknown dataset, and a missing version, which leaves 6 accepted runs.
3. It sorts the accepted runs by their stated prompt version. The current version is v3. A run at v3 is current, and a run at any other stated version is older.
4. It reports three runs at the current version and three runs at an older version.
5. It runs no evaluation and produces no score. The evaluations run count stays at zero.

## Expected result

Six runs are accepted and four are rejected, one for each named reason. The script ends by printing that all checks passed, and it raises an error instead if any built in check fails.

## What it is not

This is a reference demo of a pattern, not a full evaluation harness. It calls no model, assigns no score, and reports no finding about any model or any topic. It sorts invented runs by their stated version only, which is a first signal and not a full comparison.
