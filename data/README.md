# data/

This folder will hold the ABox: annotations of real poems and their translations.

Working format: one CSV file per ontology class, converted into Turtle by `csv_to_rdf.py` (output `imagery-data.ttl`, which imports `../ontology/imagery.ttl`). Never edit the Turtle by hand.

```bash
python3 data/check_data.py     # validate the tables
python3 data/csv_to_rdf.py     # validate, then write imagery-data.ttl
```

The validator checks columns, unique IDs, references between tables, line numbering, controlled values against the ontology, true/false cells, the rendering rules (the same as N1-N4), that a Chinese surface form really occurs in its line, and the copyright guard (quotations in the tables at most 8 words).

| File | Content | Status |
|------|---------|--------|
| `poems.csv` | 20 poems: titles, poet, genre, line count | filled |
| `lines.csv` | 100 Chinese lines; line-level feature columns (`connection_mode`, `connecting_device`, `has_emotional_turn`, `turn_description`, `has_parallelism`, `paradoxical_logic`) | text filled, features empty |
| `translations.csv` | One row per poem: cn-poetry.com address, licence, retrieval date, translator if the page names one | filled |
| `translation_lines.csv` | Translation lines aligned to source lines; only a short quotation (at most 8 words), the full text stays local (`extraction/source-translations/`) | empty |
| `images.csv` | Image concepts | empty |
| `realizations.csv` | Image realizations in source and translation lines | empty |
| `renderings.csv` | What happened to each source image (outcome, symbolism facets) | empty |
| `line_renderings.csv` | Line-level facets (juxtaposition, turn, parallelism) | empty |

IDs: `<poem>_zh` is the Chinese text, `<poem>_en` the translation, `<poem>_zh_L<n>` a line. Columns that hold controlled values take the local names from the ontology (`Visual`, `Lonely`, `Omitted`, ...). Leave a cell empty rather than guess.

Chinese text was copied on 2026-12-01 from the simplified-character version on cn-poetry.com (the poems themselves are public domain). Lines are split at punctuation; punctuation is not stored.

English texts: kept locally in `extraction/source-translations/` (git-ignored, recreate with `python3 extraction/fetch_translations.py`). Only poems whose page names no translator are in the set: 蝉 (李商隐) and 夏日南亭怀辛大 named one (Xu Yuan-chong, Kiang Kanghu) and were replaced by 虞世南《蝉》 and 李白《客中行》. Leave `translator` empty.

Rules:

- Every annotation records its method (`Manual`, `LLMDrafted`, `HumanVerified`).
- English text comes only from cn-poetry.com (CC BY-NC 4.0). Every `Translation` carries `dcterms:source` (web address) and `dcterms:license`; credit the site when publishing. Record the translator only where the page names one; do not invent a translator or year.
- Annotator disagreements are settled in the spreadsheet; the graph holds only the final value. Keep the agreement report in `extraction/evaluation.md`.
- First version: annotate only the labels that Core questions need; leave Stretch labels empty.
- Run `python3 test/run_queries.py` after changes. Invented data stays in `test/`, never here.
