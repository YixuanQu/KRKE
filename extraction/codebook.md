# Codebook v0.3 (pilot draft)

Status: **v0.3, for the pilot only.** v0.3 settles the points on which the three pilot annotations (B, C and the Claude draft) disagreed; the pilot meeting may still revise it. After the meeting this becomes v1 and is frozen: later edits may add examples but not change definitions.
Supersedes `codebook-outcome.md` (section 7 below contains it). Changes from v0.2, v0.1 and v0 are listed at the end.

Scope: only the **Core** labels (see `docs/competency-questions.md`). These columns stay **empty** in the pilot: `referent_category`, `presentation_mode`, `connecting_device`, `has_parallelism`, `parallelism_lost`, `paradoxical_logic`.

Sources: S2 = Yuan Xingpei, S3 = Sun Shaozhen (see `docs/imagery-theory-synthesis.md`). S2 was read through OCR; every claim attributed to S2 below follows the synthesis and **must be checked against the printed book** (add page numbers) before the report cites it.

General rules

- Leave a cell empty rather than guess. **Empty means "not judged" or "does not apply"; an explicit negative value (`NoSymbolism`, `false`) means "judged, and there is none".** Never write `NoSymbolism` or `false` to say "unsure".
- When unsure whether something is an image, annotate it and write `BORDERLINE: <reason>` in `note`. Never skip silently: a skipped item cannot show up as a disagreement. The only items you skip are those that a rule excludes (time words, allusion words, dream words; section 1).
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
| Not an image | **time words**: they say *when*, not *what* | 晨, 夜半, 中宵, 暮 |
| Not an image | **allusion words**: words whose point is the story or concept they call up | 知音, 伯牙 |
| Not an image | **dream words**: the word for the dream, not what is pictured in it | 梦, 梦想 |
| BORDERLINE (annotate, flag) | place names, persons who are only thought of, abstract nouns that nonetheless evoke a scene; bodily actions that may be bodily states (S3) | 故乡, 杜陵, 寒山寺, 姑苏, 故人, 客, 散发 |

An excluded item needs **no row and no note**: the rule is what excludes it. Whether the remaining BORDERLINE group counts is **open decision 1**, settled at the pilot meeting.

**Time words.** A word that only places the scene in time is not an image (晨起动征铎: 晨 is not; 夜半钟声到客船: 夜半 is not, 钟声 and 客船 are). Things that **mark** the time and can be perceived are images (月, 落日, 钟声). A word that names a visible scene is an image even when it also tells the time (落日, 晓色).

**Allusion words.** Annotate what is on the page, not what it brings to mind. A word is an allusion word when what matters in it is the story or the concept it points to and nothing can be pictured (知音 "one who understands"; 伯牙 and 钟子期 named for the story). Two cases:

- An allusion word with no picture is **not an image**. It gets no row in `images.csv` and no rendering. Write `ALLUSION: <word>, <source story>` for it in the `pilot-log.md` table, with the line id; `lines.csv` has no note column and the ontology has no place for it yet (open decision 8).
- A **perceivable thing** that also carries an allusion (琴, 蓬莱) is still an image: its source goes in `allusion_source` in `images.csv`.

**Dream words.** 梦 and 梦想 name a state of mind and a container, not a thing in the scene: they are not images. What is **pictured inside** the dream is an image, with `presence` = Imagined (section 5.1): the ducks and the pond of 商山早行 L8. Annotate those on the line where they are pictured. If the dream is only mentioned and nothing is pictured (中宵劳梦想), there is no image on that line.

**Modifier structure or coordinate structure.** Decide first which kind of pair you have.

| | Modifier structure | Coordinate structure |
|---|---|---|
| What the first word does | says where, what kind or whose the second word is | is a separate thing beside the second word |
| Test | the first word has no role of its own in the scene; "X的/之/中 Y" keeps the meaning (池中月, 江边的枫) | each word can be pictured alone and joined with 和/与 (凫和雁); each has its own place in the line |
| Image count | **one image**, never split | **one image per word** |
| Examples | 江枫, 池月, 明月, 月光 | 凫雁 (凫, 雁), 鸡声茅店月 (鸡声, 茅店, 月) |

- A modifier stays in the surface form but does not make a new image: 明月, 池月, 月光 are realizations of the image 月; 江枫 is a realization of the image 枫.
- If the line itself gives the first word a role (a separate juxtaposed item, its own predicate), the pair is coordinate even when it looks like a modifier structure: 茅店月 in 鸡声茅店月.
- When unsure, keep it as **one image** and write `BORDERLINE: <reason>`. Do not split "to be safe": a split creates images that the other annotators will not have.

**Sensory content in a separate noun.** If the sound, smell or touch sits in its own noun, that noun is **its own image** with its own modality (section 5):

- 荷风送香气: 荷风 and 香气 are two images.
- 竹露滴清响: 竹露 and 清响 are two images.

**Subject-predicate pairs** where the sensory content sits in the **verb** (乌啼, 月落): the noun is the image; the verb goes into the surface form only when it carries the sensory content (啼, not 落). This is **open decision 2**: pilot annotators choose one way, write it in the log, and the meeting fixes it.

## 2. `surface_form`, `label_zh` and `image_id`

- **`surface_form`**: the shortest lexical unit that contains the head word and any modifier fused with it (明月, not 床前明月; 池月, not 池月渐东上). It must occur in the line exactly as written (the validator checks this).
- **`label_zh`** in `images.csv`: the head word alone, the shortest word that names the thing perceived: 月 (not 明月), 枫 (not 江枫; `image_id` `feng_maple`, since 风 is `feng_wind`), 霜, 钟声, 茅店, 渔火, 竹露. **Use the whole word** when
  - dropping the modifier changes **which thing** is meant: 征铎 (铎 alone may be a ritual bell, a war bell or a wind-bell; here it is the travelling bell), 鸡声 (the sound; 鸡 alone would be the bird);
  - it is a proper name, as written in the line: 寒山寺, 姑苏城;
  - the compound has no usable head word: 山光.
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
| HumanBodyOrMind | body and bodily states | 霜鬓, 散发 |
| Imagined | mythical or only imagined | 织女星 as legend, 仙境 |
| PersonFigure | persons as images (S3) | 渔翁, 故人 |

Overlaps are expected (渔火 is Artifact or Social). Pick one, no note needed.

## 4. Symbolism (S2)

### 4.1 On the image concept (`images.csv`)

- **`symbolism`**:
  - **ConventionalSymbol** (S2: conventional): tradition has deposited a meaning in the image through repeated use (情韵义 / 象征义 in S2). Test: could an educated reader hear the same association in other poems? 月 and homesickness, 柳 and parting.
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

If an image is **only named as the object of a thought or a memory**, with no scene pictured (故乡 in 低头思故乡, 故人), leave `sensory_modality` empty. If a scene **is pictured** (the ducks and the pond in the dream of 商山早行 L8), judge its modality as usual (Visual) and record that it is not present in `presence` (section 5.1).

If an image is both seen and felt (霜满天 as cold in the air), choose the dominant one and write the other in `note`. `Synesthetic` only when the line itself fuses them, not when the annotator can think of two. Remember section 1: if the second sense sits in its own noun, that noun is a separate image.

## 5.1 `presence`: Perceived, Remembered or Imagined

Whether the image is in front of the speaker. Judge it on **each realization**, not on the concept: the same 月 is Perceived in 静夜思 and could be Remembered in another poem.

| Value | Rule | Examples |
|-------|------|----------|
| Perceived | in the speaker's present experience, reached by the senses in the scene the poem is in | 明月光 (静夜思 L1), 钟声 (枫桥夜泊 L4) |
| Remembered | something the speaker has known and now thinks of, while it is absent | 故乡 (静夜思 L4), 杜陵, 故人 |
| Imagined | neither present nor remembered: what is pictured in a dream, a wish, a future or a hypothetical event | the dream scene of 商山早行 L8; 鸣琴 in 夏日南亭 L7 (the playing that is only wished for) |

- Default is **Perceived**. Use another value only when the line or its neighbours say so (思, 忆, 梦, 欲).
- Dream contents are **Imagined** unless the poem says they are a memory.
- Remembered and Imagined are sometimes hard to tell apart. Follow the word in the line (忆, 思 → Remembered; 梦, 欲 → Imagined) and write `PRESENCE?: <the other value>` in `note`. The pilot tests whether the two can be told apart; if they cannot, they merge into one "not present" value.
- English realizations get their own value, judged from the English line; it is usually the same as the source.
- **Not yet a column.** `presence` is not in `realizations.csv` or the ontology (open decision 9). Until it is, write `PRESENCE: <value>` at the start of `note` for every realization that is **not** Perceived.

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
- *Same head word, extra words*: an adjective, a size or category word, or a possessive that only describes the same thing is **Explicated**. If the English **head word itself** is a different concept, use Generalized, Specified or Substituted instead.
- *A place name with an added category word* (the English names what kind of place it is) is Explicated, not Specified: the place is the same.

**Pilot decisions** (use these as models; English words are at most 8 words, from the pilot translations):

| Source image | English | Outcome | Why |
|--------------|---------|---------|-----|
| 故乡 | home | Retained | same concept (the place one comes from); nothing added |
| 茅店 | small inn | Explicated | same head word (inn); *small* is added; write `modifier lost: 茅` in `note` |
| 杜陵 | Duling Tomb | Explicated | same place; *Tomb* is an added word that says what kind of place it is, not a narrower concept |
| 清响 | music | Specified | the head word is narrower: every music is a sound, not every sound is music |

### 7.2 Then: the pass for Added images

After all Chinese images of a poem are done, read the English once more and look for words **with no source counterpart**. For each such word, decide **Added or Explicated** with these questions, in order:

1. Does it name a **thing, person, sound, smell or light** that can be pictured **on its own**, with its own noun and its own place in the scene (a fisherman, a shadow, a waterfall)? → a new image: **Added**.
2. Does it only **describe, locate or make explicit** something the source image already has (an adjective, a genitive, a possessive, a category word: *small inn*, *my boat*, *Duling Tomb*)? → **Explicated** on that source image (7.1), not Added.
3. A **person implied by the source** (渔火 implies someone fishing): Added only when the English makes the person a **noun with its own action** (a fisherman who sits, watches, rows); Explicated when the person is only a modifier inside another phrase (*fishing lights*).
4. A noun that exists only **because of** an existing image (the shadow of a tree): it is still Added if it can be pictured alone. Write `BORDERLINE: depends on <image>` in `note`.

Words that only complete English grammar (articles, prepositions, "there is") never count. For an Added image, add:

- a row in `images.csv` if the concept is new (section 2, last point),
- an English realization (`lang=en`, `note`: `ADDED`),
- a rendering with `outcome=Added` and **no** `source_realization_id`.

Applied to 枫桥夜泊 L2: *fisherman* is Added (own noun, own action); *shadows* is Added and BORDERLINE (it depends on the maples).

An added word that only modifies the head word of a source image is not Added: see Explicated in 7.1.

## 8. Line-level labels

**`connection_mode`** (S2, 意象并置). Judge **each line separately**, and only the relations **between two annotated images of that line**.

- *Juxtaposed*: the images stand side by side and no verb, preposition or particle states their relation (鸡声茅店月, 人迹板桥霜; 月落乌啼霜满天).
- *Connected*: a verb, preposition, particle or **locative word** (前, 上, 下, 中, 外, 边) states how one image acts on or relates to another (荷风送香气, 夜半钟声到客船, 床前明月光).
- A verb or preposition that links an image to something that is **not an annotated image** (a feeling, a state, an act of seeing: 愁眠, 思, 望) is **not** a connection between images. 江枫渔火对愁眠: 江枫 and 渔火 stand side by side and nothing between them states a relation; 对 joins them to 愁眠, which is not an image. The line is **Juxtaposed**.
- A line with **fewer than two images** has no relation to judge: leave `connection_mode` empty (疑是地上霜, 举头望明月).

**`has_emotional_turn`** (S3, 意脉). Three things are easy to confuse; only the first two are turns.

| Thing | A turn? | Example |
|-------|---------|---------|
| **First appearance**: the poem moves from scene or narration to a stated feeling | yes, on the line where the feeling is **first stated** | 静夜思 L4 (思故乡), not L3 (举头), which only leads to it; 商山早行 L2 (客行悲故乡) |
| **Change of quality**: the feeling becomes a different kind (calm → longing, grief → relief) | yes, on the line where it changes | |
| **Shift of narrative focus**: from the road to the dream, from the scene back to the same feeling | **no** | 商山早行 L7 (因思杜陵梦): the homesickness of L2, seen through a dream |

- If the poem **opens with the feeling**, there is no first-appearance turn; only a change of quality counts.
- Normally a poem has one turn. A second one is allowed only for another change of quality; mark each such line. Do not mark a turn on every line.
- Always add `turn_description`, one sentence, on the turn line. Mention a preparing line (静夜思 L3) or a later focus shift (商山早行 L7) there. Leave the column empty on the other lines.

**Line renderings** (`line_renderings.csv`): one row for each source line that is **Juxtaposed** or has an **emotional turn**. `target_line_id` is the aligned English line from `translation_lines.csv`.

| Column | Fill in |
|--------|---------|
| `juxtaposition_broken` | `true` if the Chinese line is Juxtaposed and the English **states a relation** between its images: a preposition of place or time (*under*, *in*), a verb whose subject or object is one of the images, or a new participant acting on them; `false` if the English keeps them side by side, **including when only a list conjunction (*and*, a comma) joins them**, because that states no relation; empty if the line is not Juxtaposed |
| `added_connective` | the relating word (one to three words) when `juxtaposition_broken=true`; never a bare *and* |
| `turn_lost` | `true` if the emotional turn in the source line cannot be recovered from the English line; `false` if it can; empty if the line has no turn |

## 9. Provenance of each rule

| Label | Source |
|-------|--------|
| image definition, five categories, symbolism, juxtaposition | S2 |
| widened image (persons, senses, bodily states), contextual tone, emotional turn | S3 |
| outcome values and decision order, `symbolism_lost` and `symbolism_explained` (and their line scope), ID rules, the rules added in v0.2 | project (to be tested on the pilot) |
| time, allusion and dream words; `presence`; modifier vs coordinate structure; the Added vs Explicated questions; the three kinds of turn; what breaks a juxtaposition (v0.3) | project, drawn from the disagreements of the three pilot annotations (to be tested) |

## 10. Open decisions for the pilot meeting

1. Do place names, persons who are only thought of, abstract nouns and bodily actions count (BORDERLINE group, section 1)? *(v0.3 settles time words, allusion words and dream words: they do not.)*
2. How to split subject-predicate pairs whose sensory content is in the verb (乌啼, 月落).
3. Boundaries of Generalized, Specified, Substituted, Explicated.
4. Final tone list and its definitions (Puzzled was added in v0.2 for the pilot; keep it or not).
5. Whether `symbolism` should be decided on the concept or on each realization (月 is nostalgic in 静夜思, closer to serene in 竹里馆).
6. Whether one image can have two modalities in the data.
7. Whether `conventional_connotation` needs its own value list for associations that are not feelings (integrity, parting, love), instead of the tone list.
8. Where to record allusions that are not images (知音, 伯牙). Questions C1 and C2 ask about allusions lost in translation, and these words have no rendering. Options: keep the pilot-log notes and count them after the pilot; add an `Allusion` class with its own outcome.
9. Adding `presence` (Perceived, Remembered, Imagined) to `realizations.csv`, `data/check_data.py`, `data/csv_to_rdf.py`, the ontology (one property, three values) and the tests, then filling it for the four pilot poems.
10. Whether Remembered and Imagined can be told apart in practice (section 5.1); if not, merge them into one "not present" value.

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

**Decided for v0.3**, after comparing the three pilot annotations (B, C and the Claude draft):

| # | Question | Decision | Section |
|---|----------|----------|---------|
| k | Time words (晨, 夜半, 中宵) | Not images; no row | 1 |
| l | Allusion words (知音, 伯牙) | Not images; recorded as `ALLUSION:` in the pilot log | 1 |
| m | Dream words (梦, 梦想) and dream contents | The word is not an image; what is pictured is, with `presence` Imagined | 1, 5.1 |
| n | Presence of an image | Perceived, Remembered or Imagined, per realization | 5.1 |
| o | Modifier or coordinate structure | Modifier (江枫, 池月): one image. Coordinate (凫雁): one per word | 1, 2 |
| p | Label of a modifier structure | The head word (枫), unless the modifier fixes the sense (征铎), a proper name or a word with no head | 2 |
| q | Added or Explicated | A new thing that can be pictured alone is Added; a description of an existing image is Explicated | 7.2 |
| r | A link to something that is not an image (对愁眠) | Does not count as a connection between images | 8 |
| s | A bare *and* or comma in the English | Does not break a juxtaposition | 8 |
| t | Emotional turn | First appearance or change of quality; a shift of focus is not a turn | 8 |
| u | Outcomes of 故乡, 茅店, 杜陵, 清响 | Retained, Explicated, Explicated, Specified | 7.1 |

---

## Changes from v0.2

Decided from the disagreements between the three pilot annotations (B, C and the Claude draft). **Pilot rows to recheck** are listed after the changes.

- Section 1: time words, allusion words and dream words are not images (no row, no note). New rule to tell modifier structures (one image: 江枫, 池月) from coordinate structures (one image per word: 凫雁). The BORDERLINE group loses 知音 and 梦想 and gains 故人 and 客.
- Section 2: `label_zh` is the head word (枫 for 江枫), with three exceptions that use the whole word: the modifier fixes the sense (征铎), proper names (寒山寺), words without a head word (山光).
- Section 3: examples no longer list 梦 or 知音.
- Section 4.1: the example "月 and 故乡" now reads "月 and homesickness" (故乡 is NoSymbolism, section 4.1 above).
- Section 5: an image that is only the object of a thought stays empty; a pictured scene (the dream of 商山早行 L8) gets a modality.
- Section 5.1 (new): `presence` with three values. Not yet a column; written as `PRESENCE:` in `note` for now.
- Section 7.1: new rules for same head word with extra words, and for place names; four worked decisions (故乡, 茅店, 杜陵, 清响).
- Section 7.2: four questions to tell Added from Explicated.
- Section 8: only relations between annotated images make a line Connected (对愁眠 does not). Three kinds of turn, of which a shift of focus is not one. A bare *and* does not break a juxtaposition.
- General rules: empty means "not judged or not applicable"; `NoSymbolism` and `false` are never a way to say "unsure".
- Section 10: open decisions 8, 9 and 10 added; decision 1 narrowed.

**Pilot rows to recheck against v0.3:**

- 知音, 梦, 梦想, 晨, 夜半, 中宵: no longer images; their rows and renderings are removed, and the allusion goes into the log.
- 凫雁 (split into 凫 and 雁) and 江枫 (one image, label 枫); 征铎 (label whole, `zhengduo`).
- Every `juxtaposition_broken=true` whose only added word is *and* (商山早行 L3, L4).
- The emotional turn of 商山早行 (L2 now, L7 in the A and B drafts).
- Outcomes of 茅店, 杜陵, 清响, 故乡.
- Possible Added images missed in 枫桥夜泊 L2 and elsewhere (only C marked any).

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
