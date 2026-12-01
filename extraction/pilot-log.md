# Pilot log

Collects everything the pilot (静夜思, 商山早行, 枫桥夜泊, 夏日南亭怀辛大; 26 lines) teaches about the rules. **Do not edit `codebook.md` during the pilot**: write here, and change the codebook once, after the meeting.

How to use: each annotator adds rows to their own section while annotating, and does not read the others' sections until everyone has finished. Entries from the LLM run go under "LLM".

## How to run the pilot

Rules for what to label are in `codebook.md`; this section only says how to work.

**Setup**

1. Run `git pull` first, so that `data/translation_lines.csv` holds the shared alignment. Then copy the tables into your own folder: `cp -r data extraction/pilot/annotator-X` (X = A, B or C). Edit only your copy, and write only in your own section of this log.
2. Check your copy at any time with `python3 data/check_data.py extraction/pilot/annotator-X`.
3. Every row gets `annotation_method=Manual` and your `annotator` code.
4. Read the English text only from `extraction/source-translations/` (run `python3 extraction/fetch_translations.py` if it is empty). In the tables, quote at most 8 words.
5. Do not look at another annotator's folder or log section, or at the LLM output, until you have handed in.

**Order for each poem**

| Step | Table | What to do |
|------|-------|------------|
| 1 | `translation_lines.csv` | **Already done by B for the four pilot poems** (shared, in `data/`). Use it as it is; do not align again. If you think a row is wrong, do not edit it: log it in your section of this log. |
| 2 | `images.csv`, `realizations.csv` (zh) | Mark source images (`codebook.md` sections 1-6). |
| 3 | `realizations.csv` (en) | Mark the English word or phrase for each source image. |
| 4 | `renderings.csv` | One row per source image: outcome (section 7), symbolism facets. |
| 5 | `lines.csv`, `line_renderings.csv` | Connection mode, emotional turn, then what the translation did to them (section 8). |

**IDs.** `image_id` is the pinyin of the head noun (`yue`, `shuang`). Realizations are `<poem>_zh_L<n>_<pinyin>` and `<poem>_en_L<n>_<pinyin>`. Annotators are compared on line plus surface form, not on IDs, so small ID differences do not matter.

**Do in every case**

- Unsure whether something is an image: annotate it and write `BORDERLINE: <reason>` in `note`. Never skip.
- Unsure of a value: leave the cell empty, and put the problem in your section of this log.
- Choice between two adjacent outcome values: one sentence of reasoning in `note`.
- A tone you need is not in the list: log it under "Missing tone values", leave the cell empty.

**Where each poem is likely to cause trouble**

| Poem | Lines to watch | Codebook |
|------|----------------|----------|
| 静夜思 | 床 (what the translation does with it); 霜 (metaphor in L2); 月 in L1 and L3 (one image, two realizations); 故乡 (BORDERLINE) | 1, 4, 7 |
| 商山早行 | L3-L4 juxtaposition and whether English adds connectives; the many images in L1-L8; 杜陵 (BORDERLINE); where the turn is | 1, 8 |
| 枫桥夜泊 | 乌啼 and 月落 (open decision 2); 霜满天 (modality); 寒山寺 (BORDERLINE); 愁眠 (not an image) | 1, 5 |
| 夏日南亭怀辛大 | 荷风送香气 (Olfactory in English?); 竹露滴清响; 鸣琴 and 知音 (allusion, `symbolism_lost`, `symbolism_explained`); the turn at L7-L8 | 4, 5, 8 |

**Hand in** (before the meeting): your folder (it must pass `check_data.py`), your section of this log, and a list of your BORDERLINE items.

## Entry format

| Field | Content |
|-------|---------|
| Where | poem and line (e.g. `fengqiaoyebo_zh_L1`) |
| Item | the word or label in question |
| Problem | which rule was unclear, or which value is missing |
| My choice | what you put in the CSV, and why (one sentence) |

## Annotator A

| Where | Item | Problem | My choice |
|-------|------|---------|-----------|
| | | | |

## Annotator B

| Where | Item | Problem | My choice |
|-------|------|---------|-----------|
| | | | |

## Annotator C

| Where | Item | Problem | My choice |
|-------|------|---------|-----------|
| | | | |

## LLM (prompt v1)

| Where | Item | Problem | Choice |
|-------|------|---------|--------|
| | | | |

## Missing tone values

List any tone you needed that is not in the provisional list (`codebook.md` section 6), with the line where you needed it.

-

## Decisions at the meeting

One row per open decision in `codebook.md` section 10. Fill in after the meeting; this becomes the change list for v1.

| # | Question | Decision | Rule text for v1 |
|---|----------|----------|------------------|
| 1 | Do place names, allusions and abstract nouns count? | | |
| 2 | How to split subject-predicate sound and motion pairs | | |
| 3 | Boundaries of Generalized, Specified, Substituted, Explicated | | |
| 4 | Final tone list and definitions | | |
| 5 | `symbolism` on the concept or on each realization | | |
| 6 | One or two modalities per image | | |

Agreement figures go in `extraction/evaluation.md`, not here.
