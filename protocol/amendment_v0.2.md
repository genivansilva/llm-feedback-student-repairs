# Amendment v0.2 to the protocol (2 Dec 2026)

English translation of `original_pt/emenda_v0.2.md`.

## State at the time of the amendment

- Protocol v0.1 frozen in commit e9d1718 (2 Dec 2026, 10:36, UTC-3), release v0.1-protocol, DOI 10.5281/zenodo.24751205.
- Generation of the 7,416 test-set messages completed after the freeze (first call at 10:43). The three response files are frozen with hashes in `hashes_sha256.txt`.
- No test-set message has been classified, either by the LLM-based rater or by people. None has been read, except the end of one message from case C096, seen while testing the script that builds the rater's items.

## Motivation

During the Task 1 review, rater 1 observed that many targets are surface adjustments in the last step before passing, not the central difficulties of the trajectory. An external analysis of this concern pointed out three risks: taking the identification of the repair as a measure of the value of feedback for learning; attributing to the tested element a gain that comes from the grader already exposing the problem; and rewarding messages that hit the target without distinguishing the form of help they offer. The table below, computed only from the human reference and the output of the first failing test, with no model message, sizes the issue.

| What the first failing test shows | Only Output, Input or Names targets | At least one Condition, Calculation, Repetition, Lists or Functions target |
|---|---|---|
| Exception that names the target (undefined name) | 46 cases, 31 tasks | 5 cases, 5 tasks |
| Other exception | 58 cases, 16 tasks | 20 cases, 14 tasks |
| Different output only, no clue | 104 cases, 34 tasks | 76 cases, 32 tasks |

## Changes

1. Purpose and the criterion's conclusion reworded in terms of diagnostic pertinence. The decision rule, thresholds and main analysis do not change.
2. Secondary analysis, with no role in the decision: the R, E and S contrasts against Base on the 180 cases with no clue from the grader and on the 76 of those with a logic target (`04_analise/estratos_casos.csv`, produced by `estratos_casos.py`).
3. Exploratory form-of-help field on the 288 messages classified by the co-authors: repeats the symptom, locates, explains the cause, proposes a check, gives away the change. No role in the decision.
4. Scope limit recorded: the cases are the last obstacle before passing, and the reference identifies the program's defect, not the student's knowledge.

The full text is in `decision_rules.md` (v0.2).

## Hashes

Hashes were added for the three generation response files, the scripts and the strata file. The hash of `02_geracao/executar_geracao.py` changed because its configuration block now points to the test-set prompts: replacing `PROMPTS = "prompts_avaliacao.jsonl"` with `PROMPTS = "prompts_ensaio_eco.jsonl"` restores the hash recorded in v0.1 (40d90d8d…).
