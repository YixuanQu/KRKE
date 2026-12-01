# extraction/

The LLM-assisted step that drafts annotations before a person verifies them.

```
extraction/
├── fetch_translations.py   # downloads the English texts into source-translations/
├── source-translations/    # LOCAL ONLY, git-ignored: one .txt per poem
├── codebook-outcome.md     # draft decision order for rendering outcomes
├── prompts/         # the exact prompts used, one file per version
├── raw/             # unedited LLM output, one file per poem and prompt version
└── evaluation.md    # draft vs verified: agreement per label (to be written)
```

Rules:

- Save every prompt and every raw output; do not edit raw output.
- Mark LLM drafts `LLMDrafted`; mark them `HumanVerified` only after a person has checked them.
- Report agreement at least for `contextualTone`, `hasEmotionalTurn` and `outcome`.
- The LLM sees the Chinese text and the cn-poetry.com translation only; it does not decide the final label.

English texts: run `python3 extraction/fetch_translations.py`. The files in `source-translations/` are working copies for annotation and LLM drafting; they are git-ignored because the translations may be third-party copyright. Quote only short phrases in the repository.
