# Codebook v0.2 (pilot draft)

Status: **v0.2, for the pilot only.** After the pilot meeting this becomes v1 and is frozen: later edits may add examples but not change definitions.
Supersedes `codebook-outcome.md` (section 7 below contains it). Changes from v0.1 and from v0 are listed at the end.

Scope: only the **Core** labels (see `docs/competency-questions.md`). These columns stay **empty** in the pilot: `referent_category`, `presentation_mode`, `connecting_device`, `has_parallelism`, `parallelism_lost`, `paradoxical_logic`.

Sources: S2 = Yuan Xingpei, S3 = Sun Shaozhen (see `docs/imagery-theory-synthesis.md`). S2 was read through OCR; every claim attributed to S2 below follows the synthesis and **must be checked against the printed book** (add page numbers) before the report cites it.

General rules

- Leave a cell empty rather than guess. When unsure whether something is an image, annotate it and write `BORDERLINE: <reason>` in `note`. Never skip silently: a skipped item cannot show up as a disagreement.
- Whenever you choose between two adjacent values, write one sentence of reasoning in `note`.
- If an AI assistant helped with any judgment (finding English counterparts, choosing a tone or an outcome), say so in your section of `pilot-log.md`, with the rows it concerns. Agreement figures treat those rows separately.
- Chinese examples come from the 20 poems (public domain). English examples marked *(invented)* are made up to show the rule, not quotations.
- Order of work for each poem: section 1-6 for the Chinese images, then their English counterparts, then section 7 (one rendering per Chinese image, then the pass for Added images), then section 8.

---

## 1. What counts as an image

**Principle (S2).** An image (意象) is an objective object (物象) into which the poet's feeling is fused. In a poem a thing is an image when it appears as part of the scene or the experience, and therefore carries feeling, not when it is only named in a statement.
**Widening (S3).** The object need not be seen: persons, the poet's own self, sounds, smells and bodily states can be images (渔翁, 钟声, 香气).

**Test.** Annotate a word or phrase as an image if **both** hold:

1. It refers to a thing, person, sound, smell or bodily state that can be perceived or pictured.
2. It is part of what the poem shows, not a statement of the poet's feeling or a judgement.

| Decision | Cases | Examples |
|----------|-------|----------|
| Image | concrete things, natural scenes, objects, persons, sounds, smells | 明月, 霜, 鸡声, 茅店, 钟声, 江枫, 渔火, 荷风, 香气, 竹露, 清响, 鸣琴 |
| Not an image | words that state a feeling or a judgement | 愁(眠), 悲(故乡), 恨, 思 |
| Not an image | movements of the head or eyes that only frame the seeing | 举头, 低头 |
| BORDERLINE (annotate, flag) | place names, allusions, abstract nouns that nonetheless evoke a scene; bodily actions that may be bodily states (S3) | 故乡, 杜陵, 寒山寺, 姑苏, 知音, 梦想, 散发 |

Whether the BORDERLINE group counts is **open decision 1**, settled at the pilot meeting.

**One image per head word.** A modifier stays in the surface form but does not make a new image: 明月, 池月, 月光 are all realizations of the image 月. Two nouns side by side are two images only if each can be pictured alone: 鸡声茅店月 has three images, 鸡声, 茅店, 月.

**Sensory content in a separate noun.** If the sound, smell or touch sits in its own noun, that noun is **its own image** with its own modality (section 5):

- 荷风送香气: 荷风 and 香气 are two images.
- 竹露滴清响: 竹露 and 清响 are two images.

**Subject-predicate pairs** where the sensory content sits in the **verb** (乌啼, 月落): the noun is the image; the verb goes into the surface form only when it carries the sensory content (啼, not 落). This is **open decision 2**: pilot annotators choose one way, write it in the log, and the meeting fixes it.

## 2. `surface_form`, `label_zh` and `image_id`

- **`surface_form`**: the shortest lexical unit that contains the head word and any modifier fused with it (明月, not 床前明月; 池月, not 池月渐东上). It must occur in the line exactly as written (the validator checks this).
- **`label_zh`** in `images.csv`: the head word alone, the shortest word that names the thing perceived: 月 (not 明月), 霜, 鸡声 (the sound; 鸡 alone would be the bird), 钟声, 茅店, 渔火, 竹露.
- **`image_id`**: the pinyin of `label_zh`, lower case, no tones, no spaces: 月 `yue`, 鸡声 `jisheng`, 茅店 `maodian`, 人迹 `renji`.
- **Same concept, same ID.** The same image in two lines, or in two poems, shares one `image_id` and gets two realizations. Before adding a row to `images.csv`, check whether the concept is already there.
- **Homophones get a suffix.** If two *different* concepts would get the same pinyin, add an English suffix to **both**, with an underscore: 竹 `zhu_bamboo`, 渚 `zhu_islet`. Check `images.csv` for the bare pinyin before you add a new one; if you find it belongs to a different concept, rename both.
- **English realizations** (`lang=en`) use the same `image_id` as the source image they render. Their `surface_form` is the English word or phrase, a few words only (at most 8).
- **Images that exist only in English** (section 7, Added) get their own row in `images.csv`: `label_zh` is your Chinese gloss of the English word, `label_en` the English word, and `note` in the realization says `ADDED`. *(invented: an added "waterfall" → `pubu`, label_zh 瀑布.)*

## 3. `referent_category` (S2, coarse index): not annotated in the pilot

Where the object comes from, not what it means (S3 warns that classifying by object misses what matters). This label is not compared across annotators, so the pilot leaves it empty; it is filled during the main annotation.

| Value | Use for | Examples |
|-------|---------|----------|
| Natural | natural scenes and creatures | 月, 霜, 山, 鸟, 猿, 荷, 竹 |
| Social | places and things of human society | 驿墙, 板桥, 茅店, 寒山寺 |
| Artifact | made objects | 床, 铎, 琴, 渔火 |
| HumanBodyOrMind | body, mind, dream | 梦, 霜鬓 |
| Imagined | mythical or only imagined | 织女星 as legend, 仙境 |
| PersonFigure | persons as images (S3) | 渔翁, 知音 as a person |

Overlaps are expected (渔火 is Artifact or Social). Pick one, no note needed.

## 4. Symbolism (S2)

### 4.1 On the image concept (`images.csv`)

- **`symbolism`**:
  - **ConventionalSymbol** (S2: conventional): tradition has deposited a meaning in the image through repeated use (情韵义 / 象征义 in S2). Test: could an educated reader hear the same association in other poems? 月 and 故乡, 柳 and parting.
  - **PersonalSymbol** (S2: personal): the meaning belongs to this poet's own use and has not become shared.
  - **NoSymbolism**: the image is only scene.
  - A word that **directly names the object of the feeling** (故乡, 家) does not stand for anything else: it is NoSymbolism, even when the poem is about longing for it.
  - Empty if unsure.
- **`conventional_connotation`**: the tone value (section 6) the tradition assigns. Fill it only when `symbolism=ConventionalSymbol` **and** the association is a feeling in the tone list (月 → Nostalgic). If the association is not a feeling (蝉 → integrity, 柳 → parting, 红豆 → love), leave the cell empty and write `SYMBOL: <association in a few words>` in the `note` of the first Chinese realization. Whether this column needs its own value list is **open decision 7**.
- Do not use these columns for what the image means in this poem: that is `contextual_tone`.

### 4.2 On each rendering (`renderings.csv`)

Fill these two only when the image's `symbolism` is ConventionalSymbol or PersonalSymbol; otherwise leave both empty.

| Column | `true` when | `false` when |
|--------|-------------|--------------|
| `symbolism_lost` | an English reader **cannot recover** the association from the translation (the image is omitted, replaced by something without that association, or kept in a context that no longer evokes it) | the association is still recoverable from the English |
| `symbolism_explained` | the translation **adds words that state** the symbolic meaning or the allusion | no such words are added |

Both can be `false` (association kept implicitly). They cannot both be `true`. Write one sentence in `note` for every `true`.

**Scope: judge each rendering on its aligned English line only.** Do not look ahead to later lines. Whether a symbol survives in the whole poem is **not annotated**: a query derives it from all renderings of that image in the poem (lost in some lines, kept in others). Example: in 静夜思, 明月 in L1 becomes "gleam" (`symbolism_lost=true`: the moon is not named in that line), and 明月 in L3 becomes "moonlight" (`false`); the query reports the moon's symbolism as lost in L1 and kept in L3.

Used by questions C1 and C2.

## 5. `sensory_modality` (S3)

Judge how the reader **meets the image in this line**, not what the word usually is.

| Value | Rule | Example |
|-------|------|---------|
| Visual | seen | 明月, 茅店, 渔火, 竹露 |
| Auditory | heard | 鸡声, 钟声, 清响 |
| Olfactory | smelled | 香气 |
| Tactile | felt on the skin | 荷风 (felt as coolness), 夕凉 |
| Gustatory | tasted | |
| Bodily | an internal bodily state: illness, fatigue, drunkenness, felt from inside | |
| Synesthetic | two senses fused in one image, and neither dominates | |

If an image is **thought of or remembered rather than perceived** (故乡 in 低头思故乡), leave `sensory_modality` empty.

If an image is both seen and felt (霜满天 as cold in the air), choose the dominant one and write the other in `note`. `Synesthetic` only when the line itself fuses them, not when the annotator can think of two. Remember section 1: if the second sense sits in its own noun, that noun is a separate image.

## 6. `contextual_tone` (S3) and the tone list

Tone **in this poem and this line**, set by the annotator. It may differ from `conventional_connotation` (S2): record both, the difference is what question B3 asks.

Provisional list (to be revised at the meeting; **write any missing value in the pilot log, do not invent one in the CSV**):

| Value | Meaning |
|-------|---------|
| Lonely | isolation, one person facing a wide scene |
| Nostalgic | longing for home or the past |
| Desolate | bleakness, waste, autumnal emptiness |
| Serene | calm, quiet, at ease |
| Lofty | elevated, expansive, detached |
| Joyful | pleasure, brightness |
| Anxious | unrest, worry |
| Grieving | sorrow, loss |
| Puzzled | doubt, surprise, wondering what one sees (added in v0.2: a question such as "Could there have been a frost already?") |

Rules:

- One value per realization. If two seem right, take the stronger and mention the other in `note`.
- If the image itself carries **no feeling** (an object that only places the scene, such as 床 in 床前明月光), leave the cell empty.
- Judge from the line and its neighbours, not from the poem's title or from your memory of the poem's reputation.
- Translation realizations get a tone too. Judge them from the **English line and its English neighbours only**: do not copy the tone you gave the Chinese, and do not use what you know about the original poem. If the English line gives no clear tone, leave the cell empty.

## 7. Rendering `outcome`

### 7.1 One rendering per Chinese image

For every Chinese realization, find its English counterpart, then answer these questions **in order** and stop at the first match.

1. Is there **no** English counterpart? → **Omitted**. No `target_realization_id`.
2. Compare the **head word** of the English counterpart with the source image (ignore modifiers for now):
   - **Same concept**:
     - the translation adds descriptive or explanatory words around it that are not in the source → **Explicated**
     - otherwise → **Retained** (月 → moon; 明月 → moonlight)
   - **Broader** concept (every source is a kind of target) → **Generalized** *(invented: 梅 → flower)*
   - **Narrower** concept (every target is a kind of source) → **Specified** *(invented: 鸟 → nightingale)*
   - **Different** concept at a similar level, neither broader nor narrower → **Substituted** *(invented: 鸟 → bee)*

Notes on the tests:

- *Added words* for Explicated are words with no counterpart anywhere in the source line. Words that only complete English grammar (articles, prepositions, "there is") do not count.
- *Lost modifiers* (明月 → moon: 明 is not rendered) do not change the outcome: still Retained. Write `modifier lost: 明` in `note`.
- *Added words on a broader, narrower or different concept*: the outcome is Generalized, Specified or Substituted; mention the added words in `note`.
- *One source image that becomes two English words*: take the nearest as target and put the other in `note`.

### 7.2 Then: the pass for Added images

After all Chinese images of a poem are done, read the English once more and look for images **with no source counterpart** (a new thing, sound or comparison). For each, add:

- a row in `images.csv` if the concept is new (section 2, last point),
- an English realization (`lang=en`, `note`: `ADDED`),
- a rendering with `outcome=Added` and **no** `source_realization_id`.

An added word attached to a source image is not Added: see Explicated in 7.1.

## 8. Line-level labels

**`connection_mode`** (S2, 意象并置). Judge **each line separately**, looking at how its images are related in the Chinese.

- *Juxtaposed*: the images stand side by side and no verb, preposition or particle states their relation (鸡声茅店月, 人迹板桥霜; 月落乌啼霜满天).
- *Connected*: a verb, preposition, particle or **locative word** (前, 上, 下, 中, 外, 边) states how one image acts on or relates to another (荷风送香气, 夜半钟声到客船, 床前明月光).
- A line with **fewer than two images** has no relation to judge: leave `connection_mode` empty (疑是地上霜, 举头望明月).

**`has_emotional_turn`** (S3, 意脉). `true` on the line where the new feeling is **first stated** (from observing to missing, from calm to longing): in 静夜思 that is L4 (思故乡), not L3 (举头), which only leads to it. If an earlier line prepares the turn, mention it in `turn_description`. Always add `turn_description`, one sentence. Most poems have one turn at most; do not mark a turn on every line. Leave the column empty on the other lines.

**Line renderings** (`line_renderings.csv`): one row for each source line that is **Juxtaposed** or has an **emotional turn**. `target_line_id` is the aligned English line from `translation_lines.csv`.

| Column | Fill in |
|--------|---------|
| `juxtaposition_broken` | `true` if the Chinese line is Juxtaposed and the English joins its images with a verb, preposition or conjunction; `false` if the English keeps them side by side; empty if the line is not Juxtaposed |
| `added_connective` | the added word (one to three words) when `juxtaposition_broken=true` |
| `turn_lost` | `true` if the emotional turn in the source line cannot be recovered from the English line; `false` if it can; empty if the line has no turn |

## 9. Provenance of each rule

| Label | Source |
|-------|--------|
| image definition, five categories, symbolism, juxtaposition | S2 |
| widened image (persons, senses, bodily states), contextual tone, emotional turn | S3 |
| outcome values and decision order, `symbolism_lost` and `symbolism_explained` (and their line scope), ID rules, the rules added in v0.2 | project (to be tested on the pilot) |

## 10. Open decisions for the pilot meeting

1. Do place names, allusions, abstract nouns and bodily actions count (BORDERLINE group, section 1)?
2. How to split subject-predicate pairs whose sensory content is in the verb (乌啼, 月落).
3. Boundaries of Generalized, Specified, Substituted, Explicated.
4. Final tone list and its definitions (Puzzled was added in v0.2 for the pilot; keep it or not).
5. Whether `symbolism` should be decided on the concept or on each realization (月 is nostalgic in 静夜思, closer to serene in 竹里馆).
6. Whether one image can have two modalities in the data.
7. Whether `conventional_connotation` needs its own value list for associations that are not feelings (integrity, parting, love), instead of the tone list.

Everything the pilot teaches goes into `extraction/pilot-log.md` first; the codebook is edited once, after the meeting.

**Decided during the pilot (v0.2)**, after B's first poem (静夜思); A and C follow these from now on:

| # | Question | Decision | Section |
|---|----------|----------|---------|
| a | Do locative words (前, 上, 下) connect images? | Yes: Connected | 8 |
| b | Connection mode of a line with one image | Empty | 8 |
| c | Scope of `symbolism_lost` | The aligned English line; the whole poem is derived by a query | 4.2 |
| d | A word naming the object of the feeling (故乡) | NoSymbolism | 4.1 |
| e | Tone of an image that carries no feeling (床) | Empty | 6 |
| f | Modality of an image only thought of (故乡) | Empty | 5 |
| g | Line of the emotional turn | Where the new feeling is first stated | 8 |
| h | Tone of English realizations | From the English line and its English neighbours only; empty if unclear | 6 |
| i | Missing tone for doubt or surprise | Puzzled added (provisional) | 6 |
| j | AI help with judgments | Report it in the pilot log | General rules |

---

## Changes from v0.1

Decided by the group after B annotated 静夜思 (see the table at the end of section 10):

- Section 8: locative words (前, 上, 下, ...) make a line Connected; a line with fewer than two images gets no `connection_mode`; the emotional turn goes on the line where the new feeling is first stated.
- Section 4.2: `symbolism_lost` and `symbolism_explained` are judged on the aligned English line only; the whole-poem status is derived by a query.
- Section 4.1: a word that names the object of the feeling (故乡) is NoSymbolism.
- Section 5: images that are only thought of get no `sensory_modality`.
- Section 6: images with no feeling get no tone; English tones are judged from the English alone and may be empty; `Puzzled` added to the provisional list (also in the ontology).
- General rules: AI help with any judgment is reported in the pilot log.

## Changes from v0 to v0.1

- Section 7: the decision order is now a tree on the head word. In v0, Retained came before Explicated with "stop at the first match", so Explicated could never be reached. Added is no longer part of the per-image order: it has its own pass (7.2).
- Section 4.2: `symbolism_lost` and `symbolism_explained` are defined (they were named but had no rule).
- Section 2: `label_zh` and `image_id` rules made explicit (the head word, its pinyin); homophones get an English suffix (`zhu_bamboo`, `zhu_islet`); images that exist only in English get a row.
- Section 1: a sound, smell or touch in its own noun is a separate image (香气, 清响); 散发 moved to BORDERLINE (S3 counts bodily states); the third test condition dropped (it repeated the first).
- Section 5: the Bodily example 悲 removed (section 1 says 悲 is not an image); examples updated to match section 1.
- Section 4.1: associations that are not feelings go into `note` (`SYMBOL: ...`); open decision 7 added.
- Section 3: `referent_category` is not annotated in the pilot.
- Section 8: every line is judged separately; the line-rendering columns say when to write `true`, `false` or nothing.
