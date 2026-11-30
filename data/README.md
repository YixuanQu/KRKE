# data/

This folder will hold the ABox: annotations of real poems and their translations.

Planned layout (not created yet):

```
data/
├── annotations.xlsx        # one sheet each for poems, lines, image realizations, renderings
├── xlsx_to_rdf.py          # converts the spreadsheet into Turtle
├── imagery-data.ttl        # generated; imports ../ontology/imagery.ttl
└── catalog-v001.xml        # lets Protégé resolve the import offline
```

Rules:

- Every annotation records its method (`Manual`, `LLMDrafted`, `HumanVerified`).
- Full translation text only for public-domain translations (`publicDomain true`).
- Run `python3 test/run_queries.py` after changes. Invented data stays in `test/`, never here.
