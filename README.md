# Imagery in Tang Poems and Their English Translations

An ontology and knowledge graph for the course *Knowledge Representation and Extraction*.
It models **images (意象)** in Tang poems as language-neutral concepts, records how each image is expressed in the Chinese source and in English translations, and records **what happens to each image in translation** (retained, substituted, omitted, added, explained). Questions such as "which images are omitted by which translator?" can then be asked in SPARQL.

Status: draft v0.1. The ontology is a skeleton; no research data has been annotated yet. The only data in the repository are **invented test data**.

## Repository contents

| Path | Description |
|------|-------------|
| `ontology/imagery.ttl` | The TBox: classes, controlled vocabularies, object and datatype properties. Schema labels are English; Chinese appears as `@zh` labels. |
| `data/` | The ABox (annotations of real poems and translations). Empty for now, see `data/README.md`. |
| `queries/` | One SPARQL file per competency question (`A1`, `B1`, ...) and per negative competency question (`N1`-`N4`). Each file has a header with the question, purpose, graph pattern and expected result. |
| `test/` | Invented test data, deliberately wrong data, a catalog for offline import resolution, a test runner and the stored results. See "Tests" below. |
| `case-notes/` | One note per annotated poem: which passages, which decisions, and why. Start from `_TEMPLATE.md`. |
| `docs/imagery-theory-synthesis.md` | Which parts of the imagery theory become labels, and where each label comes from. |
| `docs/competency-questions.md` | The competency questions, the pilot poems and open design points. |
| `sources/` | Local copies of the source articles and books (PDF). Git-ignored: they are copyrighted and must not be published. |
| `CHANGELOG.md` | What changed in each version. |

## Opening the ontology

Open `ontology/imagery.ttl` in [Protégé](https://protege.stanford.edu/). To open the test data, open `test/example-test-data.ttl`; the file `test/catalog-v001.xml` lets Protégé resolve the import of the ontology locally, so keep the folder structure unchanged.

## Tests

```bash
python3 test/run_queries.py
```

The runner needs `rdflib`. It runs every query in `queries/`:

- On `test/example-test-data.ttl` each query must return the row count stated in its header (`# Test data rows: N`). The results are written to `test/results/`.
- Each negative query (`N*.rq`) must also return the row count stated in `# Bad data rows: N` on `test/bad-test-data.ttl`, which breaks one rule per query. This shows that the negative queries really detect the violation.

The test data are invented. They exercise the schema and queries; they are not research results.

## Sources and acknowledgements

The modelling draws on three sources, summarized in `docs/imagery-theory-synthesis.md`:

- Zhou Lina, Hong Liang, Gao Ziyang. 唐诗知识图谱的构建及其智能知识服务设计. *图书情报工作* 2019, 63(2): 24-33.
- Yuan Xingpei (袁行霈). *中国诗歌艺术研究* (essays on 多义性, 意境, 意象).
- Sun Shaozhen (孙绍振). 中国古典诗歌的意象和意脉——评袁行霈古典诗学观念和文本解读. *文艺争鸣* 2015(5): 24-40.

The repository structure was informed by two earlier course projects (Lector in Graphula and PROTO).

## Textual materials and copyright

Chinese poems of the Tang period are in the public domain. Translations are not necessarily so: store and quote full translation text only where the translation is in the public domain (`publicDomain true`). Otherwise record only short quotations, references and annotations. This repository must not be used to redistribute complete copyrighted texts.

## License and authors

To be decided. Add a `LICENSE` file and the author list before publishing.
