# Analysis rehearsal: expectations recorded before classification

English translation of `original_pt/expectativas_ensaio_analise.md` (SHA-256 3f3e59f1…, written on 29 Nov 2026).

Date: 29 Nov 2026, before classifying any pilot message.
Material: 168 messages from round 1 of the pilot (21 valid sequences × 8 combinations of R, E and S), classified with the Task 2 manual against the consensus reference of the pilot.
Purpose: check whether the planned analyses discriminate anything and whether they answer the decision the experiment serves, before spending the review of the 343 sequences and the generation for the 307. With 21 sequences, no number here is an effect estimate.

Decision the experiment informs: which single element (R, E or S) is added to the service in the 2027 intervention.

Reading rule: the level of a behavior the prompt instructs (not giving away the solution, not citing variables or lines, opening with the degree of alignment, ending with the JSON, fitting in five sentences, not inventing requirements, only saying "correct" when there is no sign of error) is not a finding. A finding is a difference between conditions, or the rate at which each condition violates its own instruction.

| Analysis | What would change the decision | Expectation before looking |
|---|---|---|
| A1. Aligned message (has an A), by R, E and S | A factor raising alignment by 10 points or more | Ceiling: 85% or more in every condition, because pilot defects are mostly surface defects. If so, A1 alone does not choose the element |
| A2. Non-existent defect (has a C), by factor | A factor raising C by 10 points or more counts against it; lowering it counts in favor | No firm expectation; the pilot already showed C in D11 and D19 |
| A3. Says a failing program is correct, by factor | Any factor that removes this error has value, since it is the most harmful error | Concentrated in conditions without R and without E (D10 in Base) |
| A4. Giving away the fix, by factor | S raising it by 10 points or more weighs against S | Low everywhere, by instruction; S slightly higher |
| A5. A1 within each visibility stratum (exception shown by the interpreter vs. output difference only) | E or R helping in the stratum where the interpreter is silent | Effect of R and E concentrated in the exception stratum, which is obvious by construction; the silent stratum is the one that matters |
| A6. Coverage in sequences with more than one target (D01, D05, D23) | A factor consistently raising coverage | Incomplete coverage in conditions without execution information (D01 with S already missed the variable name) |

Warning sign for the design: if A1, A2, A3 and A4 come out equal across conditions, or with only effects obvious by construction, the outcomes must be redefined before generating the 307.
