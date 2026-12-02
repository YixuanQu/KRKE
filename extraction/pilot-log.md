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
| 2 | `images.csv`, `realizations.csv` (zh) | Mark source images (`codebook.md` sections 1-6). Leave `referent_category` empty. |
| 3 | `realizations.csv` (en) | Mark the English word or phrase for each source image. |
| 4 | `renderings.csv` | One row per source image: outcome (section 7.1), symbolism facets (section 4.2). Then the pass for Added images (section 7.2). |
| 5 | `lines.csv`, `line_renderings.csv` | Connection mode, emotional turn, then what the translation did to them (section 8). |

**IDs.** `image_id` is the pinyin of the head word in `label_zh` (`yue`, `shuang`, `jisheng`); homophones of different concepts get an English suffix (`zhu_bamboo`, `zhu_islet`); see `codebook.md` section 2. Realizations are `<poem>_zh_L<n>_<image_id>` and `<poem>_en_L<n>_<image_id>`; renderings are `<poem>_r_L<n>_<image_id>`.

**How annotators are compared.** Two Chinese realizations count as the same item when they are on the **same line** and their surface forms **share at least one Chinese character** (明月 and 月 match; 竹露 and 清响 do not). IDs and the exact extent of the surface form are not compared, so small differences there do not lower agreement.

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
| 夏日南亭怀辛大 | 荷风送香气 and 竹露滴清响 (two images each: section 1); 散发 (BORDERLINE); 鸣琴 and 知音 (allusion, `symbolism_lost`, `symbolism_explained`); the turn at L7-L8 | 4, 5, 8 |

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
| jingyesi_en_L1 to L4 and all jingyesi renderings | English counterparts, English tones and outcomes | My English level | Drafted with Claude's help and reviewed by me; please note this when comparing agreement |
| jingyesi_zh_L1 | 床前 (connection_mode) | Do locative words like 前 / 上 / 下 count as connectors? The codebook only names verbs, prepositions and particles | Connected: 前 states where the moonlight is relative to the bed; first I chose Juxtaposed |
| jingyesi_zh_L2 to L4 | connection_mode | Lines with only one image: the codebook does not say what to do | Left empty |
| jingyesi_zh_L1 / en_L1 | symbolism_lost for 明月 → gleam | Judge on the aligned line or on the whole translation? The moon is missing in L1 but named in L3 | true (judged on the line); would be false on the whole poem |
| jingyesi_zh_L4 | 故乡 (symbolism) | A word that names the object of the feeling does not stand for anything else; the codebook should say this is NoSymbolism | NoSymbolism |
| jingyesi_zh_L1 | 床 (contextual_tone) | Some images carry no feeling; the codebook asks for one tone per realization | Left empty |
| jingyesi_zh_L4 | 故乡 (sensory_modality) | Thought of, not perceived: no modality fits | Left empty |
| jingyesi_zh_L4 | turn on L3 or L4 | Mark the line where the movement starts (举头) or the line where the feeling is stated (思)? | L4 (first chose L3) |
| all English tones | contextual_tone (en) | Hard to judge English "as a reader with no access to the Chinese" when we know the poem | Judged as well as possible |
| shangshanzaoxing (all) | Chinese image attributes, English counterparts, English tones and outcomes | Speed and my English level | Drafted with Claude's help from my image list and reviewed by me; please note this when comparing agreement |
| shangshanzaoxing_zh_L3 and L4 | juxtaposition_broken | Does an "and" in a list break the juxtaposition? The English still lists the images side by side | true (by the rule: a conjunction is added) |
| shangshanzaoxing_zh_L7 | 杜陵梦 (connection_mode) | One noun modifies the other (dream of Duling): side by side but not a juxtaposed scene | Connected |
| fengqiaoyebo (all) | image list corrected by Claude; Chinese image attributes | Speed and confidence | Drafted with Claude's help from my first list and reviewed by me; please note this when comparing agreement |
| fengqiaoyebo (all) | image list, Chinese image attributes, English counterparts, English tones, outcomes and line labels | Speed and my English level | Drafted with Claude's help from my first list and reviewed by me; please note this when comparing agreement |
| xiariannantingxinda (all) | image list, image attributes, English counterparts, English tones, outcomes and line labels | Speed and my English level | Drafted with Claude's help and reviewed by me; please note this when comparing agreement |

**My BORDERLINE items (13)**

| Type | Items |
|------|-------|
| Place names | 故乡 (jingyesi L4, shangshanzaoxing L2), 杜陵, 姑苏城, 寒山寺 |
| Time words | 晨, 夜半, 中宵 |
| Abstract nouns (dream) | 梦, 梦想 |
| Persons thought of | 故人 |
| Allusions | 知音 |
| Bodily actions | 散发 |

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

- Puzzled / Wondering: jingyesi_en_L2 ("Could there have been a frost already?"), a question with surprise rather than any of the eight tones

## Decisions at the meeting

One row per open decision in `codebook.md` section 10. Fill in after the meeting; this becomes the change list for v1.

| # | Question | Decision | Rule text for v1 |
|---|----------|----------|------------------|
| 1 | Do place names, allusions, abstract nouns and bodily actions count? | | |
| 2 | How to split subject-predicate sound and motion pairs | | |
| 3 | Boundaries of Generalized, Specified, Substituted, Explicated | | |
| 4 | Final tone list and definitions | | |
| 5 | `symbolism` on the concept or on each realization | | |
| 6 | One or two modalities per image | | |
| 7 | Own value list for `conventional_connotation` (associations that are not feelings) | | |

Agreement figures go in `extraction/evaluation.md`, not here.
