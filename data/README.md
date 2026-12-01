# data/

This folder will hold the ABox: annotations of real poems and their translations.

Working format: one CSV file per ontology class, converted into Turtle by a script (to be written: `csv_to_rdf.py`, output `imagery-data.ttl`, which imports `../ontology/imagery.ttl`).

| File | Content | Status |
|------|---------|--------|
| `poems.csv` | 20 poems: titles, poet, genre, line count | filled |
| `lines.csv` | 110 Chinese lines; line-level feature columns (`connection_mode`, `connecting_device`, `has_emotional_turn`, `turn_description`, `has_parallelism`, `paradoxical_logic`) | text filled, features empty |
| `translations.csv` | One row per poem: cn-poetry.com address, licence, retrieval date, translator if the page names one | filled |
| `translation_lines.csv` | Translation lines aligned to source lines; only a short quotation, never the full text | empty |
| `images.csv` | Image concepts | empty |
| `realizations.csv` | Image realizations in source and translation lines | empty |
| `renderings.csv` | What happened to each source image (outcome, symbolism facets) | empty |
| `line_renderings.csv` | Line-level facets (juxtaposition, turn, parallelism) | empty |

IDs: `<poem>_zh` is the Chinese text, `<poem>_en` the translation, `<poem>_zh_L<n>` a line. Columns that hold controlled values take the local names from the ontology (`Visual`, `Lonely`, `Omitted`, ...). Leave a cell empty rather than guess.

Chinese text was copied on 2026-12-01 from the simplified-character version on cn-poetry.com (the poems themselves are public domain). Lines are split at punctuation; punctuation is not stored.

Translators: only two pages name one, 蝉 (Xu Yuan-chong 许渊冲) and 夏日南亭怀辛大 (Kiang Kanghu). Both translations are probably still in copyright, so keep to short quotations for them.

Rules:

- Every annotation records its method (`Manual`, `LLMDrafted`, `HumanVerified`).
- English text comes only from cn-poetry.com (CC BY-NC 4.0). Every `Translation` carries `dcterms:source` (web address) and `dcterms:license`; credit the site when publishing. Record the translator only where the page names one; do not invent a translator or year.
- Annotator disagreements are settled in the spreadsheet; the graph holds only the final value. Keep the agreement report in `extraction/evaluation.md`.
- First version: annotate only the labels that Core questions need; leave Stretch labels empty.
- Run `python3 test/run_queries.py` after changes. Invented data stays in `test/`, never here.
