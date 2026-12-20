# Pattern note: check the prompt version before comparing results

## Why the version is checked before a comparison

A comparison is only as good as the sameness under it. If one run in a set used an older prompt, the difference in its results can come from the prompt rather than from the model. Checking the version first puts the problem at the intake step, where the fix is to rerun that case under the current prompt rather than to explain away a finished comparison.

Sorting accepted runs into current version and older version also gives the reviewer a clear next step. A current run can be compared at once. An older run can be kept for history while a fresh run is requested. A run with no version recorded comes back with a plain request for a complete record, while the context it carried is kept for reference.

## Why a rejected run is never sorted

A run with no identifier cannot be told apart from a repeat of itself, and a run against an unknown dataset cannot be judged against a set anyone defined. Sorting either one would produce a label that nobody can trace. Holding rejected runs out of the sort keeps each result explainable, run by run.

## Why the known dataset list lives in one place

When the known datasets are scattered, two parts of a system can accept different datasets and neither part is clearly wrong. Holding the list in one place gives the whole system a single definition of a comparable dataset, and adding a dataset becomes one deliberate edit that can be reviewed.

## Why the stated version drives the sort

The sort in this note follows the version stated with the run, not a guess about the run. A run may look detailed and still belong to an older prompt, and a short record may carry the current version. Letting the stated version drive the sort keeps the label tied to a fact supplied with the run, and a run with no stated version is reported honestly as rejected rather than guessed at.

## What the demo models

1. A known dataset list holding bias probe set, support reply set, and summary set.
2. A current version label held in one place.
3. Intake checks for identifier, duplicate, dataset, and stated version.
4. A sort of accepted runs into current version and older version by their stated prompt version.
5. A count of evaluations run, which stays at zero.

## What the demo does not model

1. Execution. The demo runs no evaluation and calls no model.
2. Scoring. The demo assigns no score to any output.
3. Review. The demo reviews no result and draws no conclusion about any model.
4. Findings. The demo reports no finding about bias or about any other topic.

## Grounding

The pattern connects to the LLM evaluation work of Nirmeet Rao and to his published GenAI research on bias mitigation in LLMs, identifier IJISRT24JUL1248. No paper methods, measurements, or findings are claimed beyond the topic and the identifier. The runs and versions in the demo are invented for illustration.
