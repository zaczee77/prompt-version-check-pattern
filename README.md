# Prompt version check pattern

A pattern note and a small runnable reference demo for checking the prompt version recorded with each evaluation run before results are compared. The pattern connects to the LLM evaluation work of Nirmeet Rao and to his published GenAI research on bias mitigation in LLMs, identifier IJISRT24JUL1248. This repository shows one small mechanism that supports that kind of work, which is a version check that sorts each accepted run into current version or older version before any comparison is trusted.

## The problem

Evaluation results only compare cleanly when every run used the same prompt. A run recorded under an older prompt version may score differently for reasons that have nothing to do with the model. A run with no version recorded cannot be placed at all. A run against an unknown dataset cannot be compared with the rest of the set.

The fix is to check each run at intake. A run needs an identifier, a dataset inside the known set, and a stated prompt version. Among accepted runs, the version label decides the sort. A run at the current version is current. A run at any other stated version is older, and that run is held out of a current comparison. A run that fails intake is never sorted. It goes back with its reason named.

## What the pattern requires

1. Every run carries an identifier, a dataset, and a stated prompt version.
2. Intake rejects a run with no identifier as a missing identifier, a repeated identifier as a duplicate item, a dataset outside the known set as an unknown dataset, and a run with no stated version as a missing version.
3. The known dataset list and the current version label are each held in one place, so every run is judged against the same set and the same label.
4. Only accepted runs are sorted, and each accepted run is reported as current version or older version based on its stated prompt version.
5. A rejected run is never sorted. It goes back with its reason named.
6. No evaluation is run by this check at any point.

## What the demo in this repository does

The demo folder contains a small reference demo in plain Python with no external packages and no network calls. It feeds 10 invented runs into the check. Six runs are accepted, four are rejected for four named reasons, and the accepted runs are reported as three at the current version and three at an older version. No evaluation is run and no score is produced. All of its built in checks pass.

The docs folder holds the pattern note: why the prompt version is checked before results are compared, why each rejection names its reason, and what the demo does and does not model.

## What this is not

This demo is not a full evaluation harness and it runs no model. It works on invented runs in memory only, reads no file from disk, and contacts no model provider. A real system would add the steps this demo does not model, such as running the evaluation, scoring the outputs, and reviewing the scores. None of those are modeled here, and no score, finding, or outcome is claimed. No paper methods, measurements, or findings are claimed beyond the topic and the identifier given above.

## Links

1. LLM eval harness: https://github.com/zaczee77/llm-eval-harness
2. LLM eval rubric pattern: https://github.com/zaczee77/llm-eval-rubric-pattern
3. Consistency check pattern: https://github.com/zaczee77/consistency-check-pattern
4. Portfolio: https://nirmeetrao.com
5. GitHub: https://github.com/Zaczee77
6. LinkedIn: https://www.linkedin.com/in/nirmeet-rao
