# What the student fixed, what the LLM pointed out

Materials for a study that evaluates LLM-generated feedback on novice programs, using as reference the repair the student made between their last failed submission and their first passing one.

## Language

The study was run in Portuguese: task statements, student code, prompts and generated messages are in Portuguese, and the prompts were sent to the models exactly as in `protocol/original_pt/`. Protocol documents are given in English, with the Portuguese originals kept alongside. When the two differ, the Portuguese original, whose hash is listed in `protocol/hashes_sha256.txt`, is the record of what was decided and run.

## Current state

Release v0.1-protocol recorded the protocol before the messages for the test set (309 repair sequences) were generated. Release v0.2-amendment records an amendment made after generation and before any of those messages was classified (`protocol/amendment_v0.2.md`).

| File | Content |
|---|---|
| `protocol/decision_rules.md` | Decision rules (v0.2): data set and exclusions, reference annotation, generation, outcomes, classification, validation samples, criterion for choosing the intervention element, statistical analysis |
| `protocol/amendment_v0.2.md` | Amendment v0.2: state of the study at the time, motivation and changes |
| `protocol/analysis_rehearsal_expectations.md` | Expectations written down before classifying the messages of the development set |
| `protocol/answer_keys_vs_statements.md` | Tasks whose expected test output contradicts or does not support the task statement, and how each is handled |
| `protocol/generation_prompts_en.md` | English translation of the instructions common to all prompt conditions and of the three varied blocks (R, E, S) |
| `protocol/evaluator_instruction_en.md` | English translation of the instruction given to the LLM-based rater |
| `protocol/analysis/comparar_tratamentos.py` | Script of the main statistical analysis (paired comparison by case, crossed resampling of tasks and students, simultaneous intervals, decision rule, secondary analysis by subset) |
| `protocol/analysis/estratos_casos.py`, `estratos_casos.csv` | Classification of each test case by defect visibility and by nature of the target, used in the secondary analysis |
| `protocol/original_pt/` | Portuguese originals: decision rules (`regras_de_decisao.md`), amendment (`emenda_v0.2.md`), rehearsal expectations, answer-key list, generation instructions as used (`instrucoes_geracao.py`) and the pilot version (`instrucoes_geracao_piloto_v1.py`), and the LLM-based rater instruction (`instrucao_avaliador_llm.md`) |
| `protocol/hashes_sha256.txt` | SHA-256 of the files frozen up to this release, with their path in the study folder |

The pilot set (24 sequences, 21 with generated messages) is the development set. Every decision taken after the pilot was taken on it, before any message for the test set was generated.

## Verification

The files listed in `hashes_sha256.txt` will be published in this repository by the time the article is submitted. To check that they did not change, run from the root of the study folder:

```
sha256sum -c protocol/hashes_sha256.txt
```

## Coming later

Reconstructed grader, ablation by change block, scripts for prompt assembly, generation and classification, generated messages, classifications, and the submitted code, with no student identification.

## License

Source code is released under the MIT License (`LICENSE`). Documents and data are released under CC BY 4.0 (`LICENSE-docs-data.md`).
