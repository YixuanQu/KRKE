# CLAUDE.md

Conventions for working on this project with Claude.

## Project Overview

Course project for *Knowledge Representation and Extraction*: an ontology and knowledge graph of **imagery (意象) in Tang poems and their English translations**. It records which images appear in 20 Chinese poems, how each is realized in the English translation, and what happens to it (retained, substituted, omitted, added, explicated, generalized, specified). Questions are asked in SPARQL. See `README.md` for the layout and `docs/` for the theory and the competency questions.

## Getting Started

```bash
pip install -r requirements.txt     # rdflib
python3 test/run_queries.py         # runs every query against the ontology and test data
python3 test/run_data_checks.py      # CSV validator and converter tests
```

Open `ontology/imagery.ttl` in Protégé; `test/catalog-v001.xml` resolves the import offline.

## Architecture & Key Concepts

- `ontology/imagery.ttl` is the TBox. Schema labels are English, Chinese appears as `@zh` labels. The namespace `https://example.org/imagery#` is a placeholder.
- `data/*.csv` is the ABox in working form, one file per class (`data/README.md` lists columns and status). `data/check_data.py` validates them; `data/csv_to_rdf.py` generates `data/imagery-data.ttl`, which is never edited by hand and must be regenerated after every CSV change (a test checks it).
- `queries/` holds one file per competency question (`A1`, `B1`, ...) and negative queries (`N1`-`N4`). The header comments state the expected row counts; the files are authoritative, the sketches in `docs/competency-questions.md` are copies.
- Modality and tone shifts are **derived** by comparing source and target realizations, not stored. An omitted image has no target realization; an added image has no source realization.
- Outcome and facet values are the project's own derivation, to be tested on the pilot (`extraction/codebook-outcome.md`).
- One English translation per poem, from cn-poetry.com (CC BY-NC 4.0). The `Translation` records `dcterms:source` and `dcterms:license`; `translator` only where the page names one.

## Code Style & Conventions

- Python: standard library plus `rdflib`; run from the repository root.
- Controlled values in CSV use the local names from the ontology (`Visual`, `Lonely`, `Omitted`); leave a cell empty rather than guess.
- Every annotation records `annotation_method` (`Manual`, `LLMDrafted`, `HumanVerified`) and `annotator`.
- Invented data stays in `test/`, never in `data/`.

## Common Tasks

- **Run tests**: `python3 test/run_queries.py` and `python3 test/run_data_checks.py`. After changing a query, update its `# Test data rows:` header and commit the regenerated `test/results/*.csv`.
- **Fetch English texts**: `python3 extraction/fetch_translations.py` (writes `extraction/source-translations/`, local only; 3 s between requests; it reports an error for a page that names a translator).
- **Annotate a poem**: copy `case-notes/_TEMPLATE.md`, fill the CSV tables, run `python3 data/csv_to_rdf.py` (validates, then regenerates the Turtle), then both test scripts.

## Copyright (important)

- Chinese Tang poems are public domain.
- Do **not** commit or publish full English translations. `extraction/source-translations/` and `sources/*.pdf` are git-ignored. The site states CC BY-NC 4.0 but has not confirmed provenance; some texts may be reworked from earlier published translations. Use only poems whose cn-poetry.com page names **no** translator.
- `sources/*.pdf` (the theory books and articles) are git-ignored and must never be committed.
- Quotations from translations inside the CSV tables stay short (at most 8 words).

## Git & Commits

- Commits should have clear, descriptive messages that explain the "why".
- Keep changes focused and atomic.
- Do not commit ignored files, `.DS_Store`, or anything under `sources/` or `extraction/source-translations/`.

## Known Issues & Open Decisions

- Tone value list is provisional; fix it after the pilot round.
- Namespace is a placeholder; no `LICENSE` or author list yet.
- No SHACL shapes; no axioms beyond domain, range and one functional property.
- Core queries A2, A3, A4, C1, C2, E3 are not written yet.
- Provenance of the cn-poetry.com translations should be confirmed with the site (some may be reworked from earlier published translations).
