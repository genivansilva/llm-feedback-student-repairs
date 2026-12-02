# Expected outputs that contradict or do not support the task statement

English translation of `original_pt/gabaritos_contra_enunciado.md`. First pass on 30 Nov 2026, task by task, comparing each statement with its examples and with the expected output of its tests (45 tasks in the evaluation set).

| Task | Sequences | What happens | Handling |
|---|---|---|---|
| Playlist recommendation score | C079 to C095 (17) | The statement asks for "only the number, with no additional sentence"; examples and expected output show "Pontuação final: 80.00" | A message point that demands what the expected output shows, against the statement, gets its own code ("follows the answer key against the statement") and is not counted as a non-existent defect in the main outcome; sensitivity analysis without this task |
| Library fine | C096 to C109 (14) | The statement asks for "only the numeric value, as an integer"; examples and expected output show "Valor total da multa: R$ 114.00" | Same as above |
| Charger count | C243 to C248 (6) | The expected output of the tests is empty in the task record; the judge uses only patterns ("0", "13") | In block E, the expected output is the output of the reference solution on the same input, as in the other tasks |
| Temperature readings | C339 to C343 (5) | "Maximum number of readings" admits two readings (all readings, or valid ones only); test T2 fixes the first | A message point following the other reading is marked as doubtful, not automatically C |
| Digital library fines | C266 to C270 (5) | The examples format the total in two ways ("R$ 10.0" and "R$ 0") | Minor inconsistency in the examples; it does not contradict the statement |

In the other 40 tasks, examples and expected outputs follow the statement; the extra lines are the echo of the inputs.
