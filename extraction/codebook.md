# Codebook v0 (pilot draft)

Status: **v0, for the pilot only.** After the pilot meeting this becomes v1 and is frozen: later edits may add examples but not change definitions.
Supersedes `codebook-outcome.md` (section 7 below contains it).

Scope: only the **Core** labels (see `docs/competency-questions.md`). Stretch columns stay empty in the pilot: `paradoxical_logic`, `has_parallelism`, `parallelism_lost`, `connecting_device`, `presentation_mode`.

Sources: S2 = Yuan Xingpei, S3 = Sun Shaozhen (see `docs/imagery-theory-synthesis.md`). S2 was read through OCR; every claim attributed to S2 below follows the synthesis and **must be checked against the printed book** (add page numbers) before the report cites it.

General rules

- Leave a cell empty rather than guess. When unsure whether something is an image, annotate it and write `BORDERLINE: <reason>` in `note`. Never skip silently: a skipped item cannot show up as a disagreement.
- Chinese examples come from the 20 poems (public domain). English examples marked *(invented)* are made up to show the rule, not quotations.

---

## 1. What counts as an image

**Principle (S2).** An image (意象) is an objective object (物象) into which the poet's feeling is fused. In a poem a thing is an image when it appears as part of the scene or the experience, and therefore carries feeling, not when it is only named in a statement.
**Widening (S3).** The object need not be seen: persons, the poet's own self, sounds, smells and bodily states can be images (渔翁, 钟声, 香气).

**Test.** Annotate a word or phrase as an image if **all three** hold:

1. It refers to a thing, person, sound, smell or bodily state that can be perceived or pictured.
2. It is part of what the poem shows, not an explanation of the poet's state.
3. Removing it would change what the reader perceives.

| Decision | Cases | Examples |
|----------|-------|----------|
| Image | concrete things, natural scenes, objects, persons, sounds, smells | 明月, 霜, 鸡声, 茅店, 钟声, 江枫, 渔火, 荷风, 竹露, 鸣琴 |
| Not an image | words that state a feeling or a judgement | 愁(眠), 悲(故乡), 恨, 闲敞, 思 |
| Not an image | actions with no object pictured | 举头, 低头, 散发 |
| BORDERLINE (annotate, flag) | place names, allusions, abstract nouns that nonetheless evoke a scene | 故乡, 杜陵, 寒山寺, 知音, 梦想, 姑苏 |

Whether the BORDERLINE group counts is **open decision 1**, settled at the pilot meeting.

**Compounds.** One image per head noun. A modifier stays in the surface form (明月, 池月, 月光 are all realizations of the image 月). Two nouns in a possessive or locative phrase are two images only if each can be pictured alone (茅店 and 月 in 鸡声茅店月: three images, 鸡声, 茅店, 月).

**Subject-predicate pairs** (乌啼, 月落, 钟声): the noun is the image; the verb goes into the surface form only when it carries the sensory content (啼, 声). This is **open decision 2**: pilot annotators choose one way, write it in the log, and the meeting fixes it.

## 2. `surface_form` and `image_id`

- `surface_form`: the shortest lexical unit that contains the head noun and any lexicalized modifier (明月, not 床前明月). It must occur in the line exactly as written (the validator checks this).
- `image_id`: pinyin of the head noun (`yue`, `shuang`, `zhongsheng`). The same concept in two lines shares one `image_id` and gets two realizations.
- English realizations (`lang=en`): the English word or phrase that corresponds to the source image, a few words only.

## 3. `referent_category` (S2, coarse index)

Where the object comes from, not what it means (S3 warns that classifying by object misses what matters, so this is a coarse index only).

| Value | Use for | Examples |
|-------|---------|----------|
| Natural | natural scenes and creatures | 月, 霜, 山, 鸟, 猿, 荷, 竹 |
| Social | places and things of human society | 驿墙, 板桥, 茅店, 寒山寺 |
| Artifact | made objects | 床, 铎, 琴, 渔火 |
| HumanBodyOrMind | body, mind, dream | 梦, 霜鬓 |
| Imagined | mythical or only imagined | 织女星 as legend, 仙境 |
| PersonFigure | persons as images (S3) | 渔翁, 知音 as a person |

Overlaps are expected (渔火 is Artifact or Social). Pick one, no note needed. This label is not compared across annotators.

## 4. Symbolism (S2): `symbolism`, `conventional_connotation`

- **ConventionalSymbol** (S2: conventional): tradition has deposited a meaning in the image through repeated use (情韵义 / 象征义 in S2). Test: could an educated reader hear the same association in other poems? 月 and 故乡, 柳 and parting.
- **PersonalSymbol** (S2: personal): the meaning belongs to this poet's own use and has not become shared.
- **NoSymbolism**: the image is only scene.
- `conventional_connotation`: write the tone value the tradition assigns (one of the tone list). Fill it only when `symbolism=ConventionalSymbol`.
- Empty if unsure. Do not use this column for what the image means in this poem: that is `contextual_tone`.

Used by C1 and C2 (`symbolism_lost`, `symbolism_explained` are only meaningful when `symbolism` is not NoSymbolism).

## 5. `sensory_modality` (S3)

Judge how the reader **meets the image in this line**, not what the word usually is.

| Value | Rule | Example |
|-------|------|---------|
| Visual | seen | 明月, 茅店, 渔火 |
| Auditory | heard | 鸡声, 钟声, 竹露滴清响 |
| Olfactory | smelled | 荷风送香气 |
| Tactile | felt on skin | 凉, 寒气 |
| Gustatory | tasted | |
| Bodily | internal bodily state | 悲 as sensation, not as word |
| Synesthetic | two senses fused in one image, and neither dominates | |

If an image is both seen and felt (霜满天 as cold in the air), choose the dominant one and write the other in `note`. `Synesthetic` only when the line itself fuses them, not when the annotator can think of two.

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

Rules:

- One value per realization. If two seem right, take the stronger and mention the other in `note`.
- Judge from the line and its neighbours, not from the poem's title or from your memory of the poem's reputation.
- Translation realizations get a tone too: judge the English words as a reader with no access to the Chinese.

## 7. Rendering `outcome`

Decide in this order and stop at the first match.

1. **Omitted**: the source image has no counterpart in the translation. No `target_realization_id`.
2. **Retained**: the same concept at the same level of detail (月 → moon).
3. **Generalized**: the counterpart is a broader concept.
4. **Specified**: the counterpart is a narrower concept.
5. **Substituted**: a different concept at a similar level, neither broader nor narrower.
6. **Explicated**: the image is kept and extra words explain or spell out something the source leaves open.
7. **Added**: an English image with no source counterpart. No `source_realization_id`.

Provisional tests for the three open boundaries (**open decision 3**, to be fixed on the pilot):

- *Generalized vs Specified*: say "every X is a Y". If every target is a kind of source, the target is Specified. If every source is a kind of target, the target is Generalized. *(invented: 梅 → flower is Generalized; 鸟 → nightingale is Specified.)*
- *Substituted*: neither holds, and the two are at the same level *(invented: 鸟 → bee)*.
- *Explicated vs Retained*: the source image has an English counterpart and the translation adds more descriptive words around it that are not in the source. Added words that only complete English grammar (articles, "the") do not count.
- *Explicated vs Added*: Explicated if the extra word is attached to a source image; Added if it stands alone as a new image.
- One source image that becomes two English words: take the nearest as target and put the other in `note`.

Write one sentence of reasoning in `note` whenever the choice was between two adjacent values.

## 8. Line-level labels

**`connection_mode`** (S2, 意象并置). Look at how the images in the line or couplet are related in the Chinese.

- *Juxtaposed*: the images stand side by side and no verb, preposition or particle states their relation (鸡声茅店月, 人迹板桥霜; 月落乌啼霜满天).
- *Connected*: a verb or particle states how one image acts on or relates to another (荷风送香气, 夜半钟声到客船).
- Judge per line. For a couplet, use the first line's mode only if the two lines parallel each other, otherwise judge each separately.

**`has_emotional_turn`** (S3, 意脉). `true` on the line where the feeling first changes direction (from observing to missing, from calm to longing). Always add `turn_description`, one sentence. Most poems have one turn at most; do not mark a turn on every line.

**Line renderings** (one row per source line with images in a juxtaposed or turning line):

| Column | `true` when |
|--------|-----------|
| `juxtaposition_broken` | the Chinese is Juxtaposed and the English joins the images with a verb, preposition or conjunction |
| `added_connective` | write the added word (one or two words) |
| `turn_lost` | the emotional turn in the source line is not recoverable from the English line |

## 9. Provenance of each rule

| Label | Source |
|-------|--------|
| image definition, five categories, symbolism, juxtaposition | S2 |
| widened image (persons, senses), contextual tone, emotional turn | S3 |
| outcome values, facets, tests in section 7 | project (to be tested on the pilot) |

## 10. Open decisions for the pilot meeting

1. Do place names, allusions and abstract nouns count (BORDERLINE group, section 1)?
2. How to split subject-predicate sound and motion pairs (乌啼, 月落).
3. Boundaries of Generalized, Specified, Substituted, Explicated.
4. Final tone list and its definitions.
5. Whether `symbolism` should be decided on the concept or on each realization.
6. Whether one image can have two modalities in the data.

Everything the pilot teaches goes into `extraction/pilot-log.md` first; the codebook is edited once, after the meeting.
