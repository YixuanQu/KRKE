# Changelog

## 0.1.0 (draft)

- Theory synthesis and annotation scheme (`docs/imagery-theory-synthesis.md`).
- Competency questions and pilot poem proposal (`docs/competency-questions.md`).
- Ontology skeleton (`ontology/imagery.ttl`): works, texts, lines, images, realizations, renderings, controlled vocabularies.
- Decision: line-level features (emotional turn, juxtaposition, parallelism) sit on a separate `LineRendering` class.
- Decision: modality and tone shifts are derived by comparing source and target realizations, not stored.
- Decision: an omitted image is recorded on `ImageRendering` (no target realization); an added image has no source realization.
- Six competency queries (`A1`, `B1`, `B2`, `B3`, `D1`, `D2`) and four negative queries (`N1`-`N4`) in `queries/`.
- Test runner, invented test data and deliberately wrong test data in `test/`.
- Project structure reorganized: `ontology/`, `data/`, `queries/`, `test/`, `case-notes/`, `docs/`, `sources/`.

### Known gaps

- Tone value list is provisional; fix it after the pilot round.
- Namespace `https://example.org/imagery#` is a placeholder.
- No SHACL shapes yet; only the negative queries check data quality.
- Most classes and properties have a label but no definition or example.
- No axioms beyond domain and range (no disjointness, functional properties or cardinality).
- No real annotations yet.
