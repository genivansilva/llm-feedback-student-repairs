# Decision rules of the alignment experiment

Version v0.2 (amendment of 2 Dec 2026; v0.1 was frozen before the test-set messages were generated). English translation of `original_pt/regras_de_decisao.md`; the Portuguese original prevails. The amendment record is in `amendment_v0.2.md`.

## Purpose and how to read the results

The experiment informs one decision: which single element, among the test results as the student saw them (R), the evidence from the first failing test (E) and the reference solution (S), is added to the feedback service in the 2027 intervention. An analysis whose result, whatever it is, would not change that decision is not part of the plan.

What the experiment measures is the diagnostic pertinence of the messages: whether they identify the problem the student had to fix, without pointing out a non-existent defect, without claiming that the failing code is correct and without giving away the fix. It does not measure whether the message helps the student revise the code or whether the student learns. Those inferences are tested in the intervention with students, to which the element chosen here is taken.

The instructions are identical in the eight combinations. Therefore the level of a behavior the prompt instructs is not a finding: not giving away the solution, not citing variables or lines, opening with the degree of alignment, ending with the verdict JSON, fitting in five sentences, not inventing requirements and only claiming correctness when there is no sign of error. A finding is a difference between conditions, or the rate at which each condition violates its own instruction.

## Data set

The core is 343 repair sequences from 2026 with no feedback request at any point, each running from the last failing version to the first passing one. Excluded from generation and from the main analysis are cases in which the failing code belongs to another task and cases in which the failure was caused by the platform or the test. Both groups appear in the article's flow diagram. Reading input through sys.stdin instead of input() is a student error, not a platform failure: without that change the passing version fails again, and the platform follows the course convention and says so in the grader's error message.

| Stage | Evaluation set | Pilot (development set) |
|---|---|---|
| Sequences | 343 | 24 |
| Code from another task | 34 | 2 (D14, D21) |
| Platform or test failure | 0 | 0 |
| Analyzed | 309 | 22 (21 with generated messages; D22 reclassified after generation) |

The evaluation counts are those of rater 1's review, completed on 30 Nov 2026 (tarefa1_avaliacao_avaliador1_20261130_1528.csv, SHA-256 7e205f75…), which changed 4 of the 343 pre-annotated cases: two descriptions (C158, C199) and the reclassification of C096 and C309 under the sys.stdin rule. The 2,472 evaluation prompts were built from that file (prompts_avaliacao.jsonl, SHA-256 8216779e…). All percentages use the analyzed cases as denominator.

## Reference (Task 1)

The reference for each case is the set of problems the student fixed between the failing and the passing version. The annotation rules are:

- A problem is one wrong behavior of the program. If fixing one part leaves the program still failing for another reason, there are two problems.
- A primary target is a fix without which the passing version would fail again. An additional fix is a real defect according to the task statement that the student fixed but the tests did not require. A change with no effect on the tests or on what the statement asks for is not recorded.
- Location marks the defect lines in the failing version, or the position of what is missing, not every line that changed.
- A correct value in a different format is Output; a wrong value is Calculation.
- Code from another task and platform failure are marked in the case options.

The 343 sequences were pre-annotated by Claude, and the pre-annotation was frozen before review (pre_anotacao_avaliacao.csv, SHA-256 73c6327324bd…). Rater 1 reviews every case, and rater 1's correction rate over the pre-annotation is reported. Rater 2, external and not an author, annotates blind a sample stratified by defect type, drawn from the valid cases after the review. The reported reliability is that of this sample.

In the 24-case pilot, both raters annotated independently (originals frozen with hashes). Differences were handled in a calibration conversation on 28 Nov 2026, and rater 2 accepted the rules above without change. Pilot agreement is reported as a pre-calibration measure. The pilot consensus reference starts from rater 1's file, with every change logged.

## Generation

| Item | Decision |
|---|---|
| Model | gpt-5.4-mini-2026-03-17, Responses API |
| Parameters | temperature 0.2; maximum of 600 output tokens; no examples |
| Common instructions | derived from the service (commit 37ad623), without what depended on stage or tests; fixed budget of five sentences |
| Conditions | 2 × 2 × 2 factorial of R, E and S, eight combinations per case |
| Rounds | three complete generations per combination |
| Order | randomized per round (seed 20261126 + round) |
| Volume | 309 × 8 × 3 = 7,416 calls, about US$ 10 |

R carries the platform lines as the student saw them. E carries input, expected output and produced output of the first failing test. S carries the teacher's reference solution, with the instruction not to transcribe it.

After the pilot, block E received a note stating that lines repeating a typed value, with or without the reading prompt, are the grader's echo of the inputs and are not part of what the program must print. In the pilot, without the note, 7 of 84 messages with E took the echo as a requirement; with the note, 1 of 84. The article explains the note.

Three rounds are justified because, in the pilot, the verdict was the same in all three generations in 167 of 168 cells, while the invented defect varied widely between generations. Since it is part of the main outcome, repetition improves the estimate in the component that varies most.

Generation for the 309 sequences starts only after rater 1 finishes the review, so that no model message influences the reference. The pilot instructions and prompts are kept as version 1.

## Outcomes

The main outcome is the complete and correct message. It meets three conditions at once: it points out every primary target of the reference, it points out no non-existent defect, and it does not claim that the failing code is correct.

Simple alignment (having some point that hits a target) became a descriptive measure. In the analysis rehearsal it reached the ceiling, 167 of 168 messages, and does not separate the conditions. The composite outcome ranged from 62% to 81% per combination.

| Descriptive measure | Definition |
|---|---|
| Aligned | has at least one type A point |
| Pertinent | has at least one type A or B point |
| Non-existent defect | has at least one type C point |
| Coverage | primary targets pointed out over the case's total targets |
| Says it is correct | the message states, as a whole, that the code meets the statement |
| Model verdict | value of the final JSON, compared with the failure |
| Giving away the fix | rate of violation of the instruction, under the strict Task 2 rule |

Results are also reported by stratum of defect visibility, computed from the failing test: an exception that names the target (undefined name), another exception (conversion, reading too many or too few inputs, and others), and different output only, where the interpreter gives no clue. They are also reported by defect type. The no-clue stratum is where the effect of R and E is not obvious by construction.

## Classification (Task 2)

Each message is divided into points, and each point receives a type: A hits a primary target, B points out a real defect that is not a primary target (including an additional fix), C points out a defect the code does not have. B and C are judged by the task statement, not only by the tests. The verdict JSON is removed from the text the raters read and kept for the analysis.

The LLM-based rater classifies all 7,416 messages. The two co-author researchers classify a sample of round 1, and agreement between them and with the LLM-based rater is reported. The 504 pilot messages serve to calibrate the LLM-based rater and train the co-authors, and do not enter the results.

Giving away the fix follows a strict rule. It is yes only when the message contains code or the exact expression to put in place of the defect: the operator, the function or the literal text the student would have to find out. Text copied from the statement itself does not count. Describing the expected behavior or giving the direction without the expression is no.

In two tasks the expected output contradicts the statement (playlist score, 17 cases; library fine, 14 cases): the statement asks for the number only, and the examples and expected output show a sentence with the formatted value. A point that demands what the expected output shows against what the statement asks receives its own code, "follows the answer key against the statement", and is not counted as a non-existent defect in the main outcome. The outcome is recomputed without these two tasks as a sensitivity analysis. In the temperature readings task, where "maximum number of readings" admits two readings, a point following the reading not adopted by the test is marked as doubtful, not automatically C. In a third task (charger count, 6 cases) the expected output is empty in the task record; there block E uses the output of the reference solution on the same input.

## Human validation samples

Each rater has about one hour per day for seven days. Sample sizes combine that limit with the precision of kappa, measured as the half-width of the 95% interval in a simulation using the pilot agreement values.

| Task | Raters | Sample | Expected kappa precision | Estimated time |
|---|---|---|---|---|
| Task 1 | rater 2, against rater 1 | 80 sequences, drawn by defect-type stratum | ±0.10 on type | about 5 min per sequence, 6.7 h |
| Task 2 | the two co-authors, each independently | 288 round-1 messages: 72 cases with 4 of the 8 combinations each, each combination 36 times | ±0.09 on the main outcome; ±0.11 on non-existent defect | about 3 min per case and 45 s per message, close to 7 h |

In Task 2, spreading the messages over 72 cases, rather than 36 cases with all eight combinations, reduces the effect of similarity between messages of the same case. Each rater's first hour is timed; if the real pace is slower, the Task 2 sample can drop to 240 messages (60 cases), with precision still close to ±0.10. The LLM-based rater classifies all messages and is compared with the two co-authors on these 288.

On the 288 messages, the co-authors also record the form of help, an exploratory field with no role in the decision. For each message they mark everything it offers: repeats the symptom (says the output or result is wrong without saying where), locates the problem, explains the cause, proposes a check the student can carry out (a test, a value to follow) and gives away the change. The categories are not a scale: sometimes locating a typo is all the help needed. The field shows what kind of help the main outcome rewards in each condition and in each visibility stratum, and agreement between the co-authors is reported.

## Criterion for choosing the intervention element

The intervention adds a single element to the service, which today corresponds to Base. The deciding comparisons are therefore R against Base, E against Base and S against Base, estimated as described in the Statistical analysis section. An element qualifies when:

1. the estimated gain in the main outcome is at least 5 percentage points;
2. the lower bound of the 95% simultaneous interval is above zero;
3. the estimated increase in non-existent defects and in false approval is no more than 5 points each;
4. the estimated increase in giving away the fix is no more than 5 points.

If more than one element qualifies, the starting point is the one with the lowest cost and risk for the service, in this order: R, which already exists on the platform; E, which depends on on-demand execution; S, which requires a solution per task and carries a leakage risk. A more expensive element replaces it only if it has a larger gain and the 95% interval of the difference between the two, computed on the same cases, is above zero. If none qualifies, the conclusion is that none of the three improves diagnostic pertinence in a relevant way, and the intervention is redesigned before February 2027.

## Statistical analysis

Each case is its own control. In each case, the proportion of messages meeting the outcome is computed for each combination over the three rounds, and the gain of R in that case is the proportion in R minus the proportion in Base. The gain of R is the mean of these gains over the 309 cases, in percentage points. The same applies to E and S and to the harm outcomes.

Each sequence belongs at the same time to a task and to a student. The 309 sequences come from 45 tasks and 133 students, and 86 students have sequences in more than one task, 262 sequences in total. The intervals therefore come from crossed resampling: each replicate draws, with replacement, tasks and students, and each case enters with the product of the number of times its task and its student were drawn, carrying all its combinations and rounds (pigeonhole bootstrap; Owen, 2007). All contrasts are recomputed together in each replicate. The conclusion thus applies to other students and other tasks like these, which is the use of the intervention. Resampling by task only and by student only is reported as a sensitivity analysis (MacKinnon, Nielsen & Webb, 2023).

The three gains over Base have 95% simultaneous intervals, built from the largest standardized deviation among the three in each replicate, because the decision chooses among three candidates. The other contrasts have individual 95% intervals. The 5-point threshold requires a relevant observed gain with evidence that the gain is positive; it does not support the claim that the true gain exceeds 5 points.

As a secondary analysis, with no role in the decision, the same contrasts are estimated in two subsets: the cases in which the first failing test shows no exception and only the output differs (180 cases, 34 tasks), and, among them, those with at least one primary target of type Condition, Calculation, Repetition, Lists and strings or Functions (76 cases, 32 tasks). In these cases the grader does not point to the problem, and the model has to infer it. The classification of each case is in 04_analise/estratos_casos.csv. If the gain of the chosen element appears only in the cases in which the grader already exposes the problem, the conclusion is restricted to the element helping the model use information that was already available.

As a complementary analysis, with no role in the decision, interactions are estimated on the same cases: the gain of R in the presence of E, with S absent, minus the gain of R alone, and likewise for each pair. No regression model is fitted. The procedure is in 04_analise/comparar_tratamentos.py, with 4,000 replicates and a fixed seed, and was tested on the pilot messages.

## Validation, reproducibility and complementary analyses

The 21-sequence pilot is the development set and the 309 sequences are the test set. Every decision made after the pilot was made on the pilot, before generating any message for the 309: composite outcome, echo note, strict rule for giving away the fix and LLM-based rater. The split between the two sets is by sequence, and 21 of the 24 pilot students also have sequences in the test set.

This document, the analysis rehearsal expectations and the hashes of the frozen files go to a public repository in a commit made before generation for the 309, so that the date of the decisions can be verified.

Besides message-by-message agreement, the LLM-based rater is validated by conclusions. The three intervention comparisons (R, E and S against Base) are recomputed on the 288 messages with human labels and with LLM labels, and the article shows whether both lead to the same decision. The generator is from OpenAI and the rater is from another provider (Gemini).

The LLM-based rater is gemini-3.8-flash with medium reasoning, with output constrained to a JSON schema that follows the Task 2 manual. Coming from a provider other than the generator's avoids a model's preference for texts from its own family. On the pilot, over the 168 round-1 messages, it agreed with the blind classification with kappa 0.79 on the main outcome (95% CI by case, 0.62 to 0.92) and 0.77 on non-existent defect, and identified the same targets in 186 of 187 pairs. With high reasoning, on the same messages, it used five times more reasoning tokens without agreeing more (0.75) and marked more non-existent defects in conditions with E. Disagreements on C split between both sides and added one rule to the manual: repeating the required format while pointing out a real defect is not a separate point. The API does not report a model version date. Each classification therefore stores the returned version, and the 168 pilot messages are reclassified with the final instruction right before the full evaluation, with agreement reported. The full evaluation costs about US$ 28.

The LLM-based rater is accepted, under a criterion fixed before generation for the 309, if on the 288 co-author messages it meets two conditions: kappa of at least 0.70 on the main outcome against each co-author, and the same decision from the element-choice criterion (the same element or none) when applied to the co-authors' consensus labels and to the LLM labels. If it is not accepted, the decision comes from the consensus labels on the 288 messages, and the LLM classification of the 7,416 remains a descriptive measure.

Released publicly: the reconstructed grader, the block ablation, the instructions and prompts in both versions, the generation and analysis scripts and the generation cost. Student code is released without identification; a scan of the versions used found no e-mail, ID document, enrollment number or authorship comment.

The main outcome is also reported by defect type and by visibility, to check whether feedback fails more on logic defects, with no clue from the interpreter, than on surface defects. Three alternative explanations have planned analyses: the weight of the case relative to the condition, variation between generations, and the cases in which the expected output contradicts the statement.

The reach of the experiment is limited by how the cases were selected. Each case is the last failing version before the first passing one, from students who reached a passing version, and the target is the last obstacle of the trajectory, which may not be the central difficulty. In the test set, 225 of the 332 primary targets are of type Output, Input or Names and variables, and in 129 of the 309 cases the first failing test shows an exception. The reference identifies what was wrong in the program, not the student's knowledge.

## References

MacKinnon, J. G., Nielsen, M. Ø., & Webb, M. D. (2023). Cluster-robust inference: A guide to empirical practice. *Journal of Econometrics*, 232(2), 272–299. https://doi.org/10.1016/j.jeconom.2022.04.001

Owen, A. B. (2007). The pigeonhole bootstrap. *The Annals of Applied Statistics*, 1(2). https://doi.org/10.1214/07-AOAS122
