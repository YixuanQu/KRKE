# extraction/

The LLM-assisted step that drafts annotations before a person verifies them.

```
extraction/
├── fetch_translations.py   # downloads the English texts into source-translations/
├── source-translations/    # LOCAL ONLY, git-ignored: one .txt per poem
├── codebook.md             # v0.2 annotation rules for the pilot (frozen as v1 after it)
├── codebook-outcome.md     # earlier draft of the outcome order; superseded by codebook.md section 7
├── pilot-log.md            # rule problems found during the pilot, and the meeting decisions
├── prompts/         # the exact prompts used, one file per version
├── raw/             # unedited LLM output, one file per poem and prompt version
└── evaluation.md    # draft vs verified: agreement per label (to be written)
```

Rules:

- Save every prompt and every raw output; do not edit raw output.
- Mark LLM drafts `LLMDrafted`; mark them `HumanVerified` only after a person has checked them.
- Report agreement at least for `contextualTone`, `hasEmotionalTurn` and `outcome`.
- The LLM sees the Chinese text and the cn-poetry.com translation only; it does not decide the final label.

English texts: run `python3 extraction/fetch_translations.py`. It writes `extraction/source-translations/<poem_id>.txt` (local only, git-ignored; each file has the source address and the licence the site states) and the translator credit shown on the page (or "none"). The folder is empty in a fresh clone: run the script to recreate it.
