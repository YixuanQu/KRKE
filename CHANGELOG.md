# Changelog

## Unreleased

- Decision: one translation per poem, from cn-poetry.com (CC BY-NC 4.0; most pages name no translator, two do).
- Ontology: removed `publicDomain`; use `dcterms:source` and `dcterms:license` on `Translation`. `translator` and `year` are optional. `inTranslation` got a domain; `outcome` is functional; vocabularies are also SKOS concepts in concept schemes.
- A1 now counts omitted images per poem (`A1_omitted_images_per_poem.rq`). C3 and E2 dropped; A4 and E1 reworded.
- New `extraction/` folder (prompts, raw output, outcome codebook draft) and an extraction workflow in the README.
- Added `requirements.txt`. Documents updated (open issue on translators resolved).
- Pilot set of 20 poems chosen (7 from the theory sources, 13 added to cover more images, senses and themes); availability on cn-poetry.com checked.
- `data/`: `poems.csv`, `lines.csv` (110 Chinese lines) and `translations.csv` filled; headers for the five annotation tables.
- `extraction/fetch_translations.py` saves the English texts into a git-ignored local folder.
- `data/check_data.py` (validator) and `data/csv_to_rdf.py` (converter, writes `data/imagery-data.ttl`); `test/run_data_checks.py` with a CSV fixture and 16 broken variants.
- Ontology: new datatype property `genre` on `Poem`.
- Two poems whose page names a translator (李商隐《蝉》, 夏日南亭怀辛大) replaced by 虞世南《蝉》 and 李白《客中行》; the pilot set is now 100 Chinese lines.
- English texts are fetched into a git-ignored local folder (`extraction/source-translations/`); the repository holds only links and short quotations until the site confirms provenance. `fetch_translations.py` reports an error for a page that names a translator.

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
- No `LICENSE` file yet (choose one and add authors).
- No SHACL shapes yet; only the negative queries check data quality.
- Most classes and properties have a label but no definition or example.
- No axioms beyond domain and range (no disjointness, functional properties or cardinality).
- No real annotations yet.
