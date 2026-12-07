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
|---|---|---|---|
| jingyesi_zh_L2 | 地 | Does a noun indicating spatial location count as an independent image? | Removed the independent image annotation because 地 functions as a spatial reference rather than a separate image, following the example in Section 8 of v0.2. |
| jingyesi_zh_L2 | 霜 | How should conventional symbolism be distinguished from contextual tone? | Retained ConventionalSymbol and Desolate at the concept level but changed contextual_tone to Puzzled to reflect the uncertainty expressed in the line. |
| jingyesi_zh_L4 | 故乡 | Can the direct object of an emotion also be classified as a conventional symbol? | Changed to NoSymbolism because 故乡 directly names the object of longing rather than symbolizing it. |
| jingyesi_zh_L4 | sensory_modality | How should an image evoked through memory without explicit sensory details be classified? | Left the field empty according to Section 5 of v0.2 because the place is remembered rather than directly perceived. |
| jingyesi_zh_L1 | 明月光 / gleam | The boundary between Generalized and Substituted is unclear when the source of light becomes unspecified. | Retained Generalized because the light remains but its source is unspecified. |
| jingyesi_zh_L1 | symbolism_lost | Should symbolism loss be evaluated within the aligned line or across the whole poem? | Changed symbolism_lost to true because the moon is not explicitly named in the aligned English line, following Section 4.2 of v0.2. |
| jingyesi_zh_L2 | symbolism_lost | Is the conventional association of frost with desolation recoverable from the aligned English line? | Left symbolism_lost empty because the association is uncertain. |
| jingyesi_zh_L1 | 床 / bed | Should an object that only establishes the scene receive a contextual tone? | Removed the contextual tone in both languages because the object has no explicit emotional colouring. |
| jingyesi_en_L1 | bright a gleam | Should the English contextual tone automatically follow the Chinese annotation? | Left contextual_tone empty because the English expression does not provide sufficient evidence of a serene tone. |
| jingyesi_zh_L1-L2 | connection_mode | Do spatial markers count as explicit connections between images? | Retained Connected for L1 but left L2 empty because only one independent image remains. |
| jingyesi_zh_L3-L4 | connection_mode | How should lines containing only one annotated image be classified? | Left the field empty according to the updated rule in Section 8 of v0.2. |
| jingyesi_zh_L3-L4 | emotional turn | How should the preparatory line and the explicit emotional turn be distinguished? | Retained L4 as the emotional turn and updated turn_description to acknowledge the preparatory role of L3. |
| shangshanzaoxing_zh_L2 | 客 | Should the traveler be treated as an image or only as the narrative subject? | Retained it as a BORDERLINE image because its status as an independent image remains uncertain. |
| shangshanzaoxing_zh_L2 | 客 | Is loneliness a conventional association of travelers or only a contextual tone? | Changed symbolism to NoSymbolism because the traveler primarily represents the narrative subject rather than an established symbol. |
| shangshanzaoxing_zh_L2 | 故乡 | Can the direct object of longing be classified as a conventional symbol? | Used NoSymbolism according to Section 4.1 of v0.2 while retaining Nostalgic as the contextual tone. |
| shangshanzaoxing_zh_L1-L6 | contextual_tone | Should scene-setting objects inherit the emotional atmosphere of the poem? | Removed unsupported tones from objects that primarily establish the scene. |
| shangshanzaoxing_en_L1-L8 | contextual_tone | Should English tones automatically follow the Chinese annotations? | Reassessed the English tones independently and left unclear values empty according to Section 6 of v0.2. |
| shangshanzaoxing_zh_L3 | 鸡声 | How should a nominal sound image be matched with a subject-predicate expression in English? | Treated the English expression as one auditory realization and retained the outcome Retained. |
| shangshanzaoxing_zh_L3 | 月 | How should contextual tone and symbolism loss be distinguished? | Used Nostalgic based on the preceding line but left symbolism_lost empty because the association is uncertain within the aligned English line. |
| shangshanzaoxing_zh_L4 | 霜 | Is the conventional association with desolation recoverable from the aligned English line? | Left symbolism_lost empty because the association is uncertain. |
| shangshanzaoxing_zh_L3 | 茅店 | How should the loss of one modifier and the addition of another be classified? | Retained Explicated because the core concept of an inn is preserved with a new description. |
| shangshanzaoxing_zh_L5 | 槲叶 | Does the English botanical identification represent the same species or a different one? | Provisionally retained Substituted pending botanical verification because the validator requires an outcome. |
| shangshanzaoxing_zh_L6 | 枳花 | How should a potentially different botanical species in the translation be classified? | Provisionally retained Substituted pending botanical verification because the validator requires an outcome. |
| shangshanzaoxing_zh_L7 | 杜陵 | Should a geographical place name be treated as an independent image? | Retained it as a BORDERLINE image and left sensory_modality empty because it is recalled rather than perceived. |
| shangshanzaoxing_zh_L7 | 杜陵 / Duling Tomb | The boundary between Specified and Explicated is unclear when a place name receives additional information. | Provisionally retained Specified because the translation appears to narrow the geographical reference. |
| shangshanzaoxing_zh_L7 | 梦 | Should a dream itself be annotated separately from the images within the dream? | Retained it as a BORDERLINE image because it introduces an imagined scene. |
| shangshanzaoxing_zh_L7 | connection_mode | Does the expression 杜陵梦 establish an explicit connection between two independent images? | Left connection_mode empty because the relationship remains unclear. |
| shangshanzaoxing_zh_L8 | 凫雁 | Should two different bird types be treated as one collective image or two separate images? | Retained the collective image provisionally pending a common segmentation rule. |
| shangshanzaoxing_zh_L8 | 凫雁 | How should partial retention of a collective image be classified? | Provisionally retained Specified because only ducks are preserved but the classification remains uncertain. |
| shangshanzaoxing_zh_L8 | sensory_modality | Can a concrete scene within a remembered dream receive a visual modality? | Retained Visual for the birds and pond because they form a pictured scene rather than merely being named objects of thought. |
| shangshanzaoxing_zh_L2-L7 | emotional turn | Should the emotional turn be placed at the first expression of homesickness or at the transition into the remembered dream? | Retained L2 as the first explicit emotional shift and acknowledged the preparatory role of L1. |
| shangshanzaoxing_zh_L3-L4 | juxtaposition_broken | Does adding a coordinating conjunction necessarily destroy poetic juxtaposition? | Retained true according to the current operational definition even though the imagery remains visually juxtaposed. |
| fengqiaoyebo_zh_L1 | 月落 / 乌啼 | Should motion and sound predicates be included in the surface form of an image? | Retained 月 as a visual image and 乌啼 as an auditory image because the sound depends on the predicate 啼. |
| fengqiaoyebo_zh_L1 | 霜 | Should frost be classified as Visual or Tactile in this context? | Retained Tactile as the dominant modality and recorded Visual as a possible secondary modality in the note. |
| fengqiaoyebo_zh_L1 | 乌 | Is desolation a conventional association of crows or only a contextual tone? | Left symbolism and conventional_connotation empty pending stronger evidence while retaining Desolate as the contextual tone. |
| fengqiaoyebo_zh_L1 | 月 / 霜 | Can their conventional associations be recovered from the aligned English line alone? | Left symbolism_lost empty because the recoverability of the conventional associations remains uncertain. |
| fengqiaoyebo_zh_L2 | 江枫 / 渔火 | Should English contextual tones inherit the Chinese emotional interpretation? | Retained Lonely in Chinese but removed it from the English counterparts because the translated scene does not explicitly express the speaker's sorrow. |
| fengqiaoyebo_zh_L2 | 渔火 / torch | Is the translation a narrower concept or a different lighting device? | Provisionally retained Specified because the translation identifies a particular lighting device. |
| fengqiaoyebo_en_L2 | shadows | Should an implied visual detail introduced by the translator count as an Added image? | Retained Added because shadows have no explicit source counterpart. |
| fengqiaoyebo_en_L2 | fisherman | Should an implied person made explicit in translation be classified as Added or Explicated? | Retained Added because the fisherman becomes an independent figure with an action in the translated scene. |
| fengqiaoyebo_zh_L3 | 姑苏 / 寒山寺 | Should geographical names and named buildings count as independent images? | Retained both as BORDERLINE images because they establish the spatial setting. |
| fengqiaoyebo_zh_L3 | 寒山寺 | Should a named building receive a contextual tone without explicit emotional evidence? | Removed Serene in both languages because the temple primarily establishes the source of the bell sound. |
| fengqiaoyebo_zh_L4 | 钟声 | How should a sound noun be matched with an English expression describing the action of producing sound? | Retained Ringing as the target surface form because it directly expresses the auditory experience. |
| fengqiaoyebo_zh_L4 | 客船 / my boat | Does an added possessive relationship justify Explicated rather than Retained? | Provisionally chose Explicated because the translation explicitly identifies the boat with the speaker. |
| fengqiaoyebo_zh_L2 | connection_mode | Can a line be Connected when the verb relates images to an emotional expression that is not an image? | Changed to Juxtaposed because 江枫 and 渔火 are not explicitly connected to each other. |
| fengqiaoyebo_zh_L2 | juxtaposition_broken | Does the addition of a figure and explicit spatial relations change the source juxtaposition? | Chose true because the translation reorganizes the images through the fisherman's actions and explicit relations. |
| fengqiaoyebo_zh_L2 | emotional turn | Does the first explicit expression of sorrow constitute an emotional turn? | Retained L2 as the emotional turn and acknowledged the preparatory role of L1. |
| fengqiaoyebo_zh_L2 | turn_lost | Does omitting explicit sorrow count as losing the emotional turn if the general atmosphere remains similar? | Retained true because the explicit emotional shift cannot be recovered from the aligned English line. |
| fengqiaoyebo_zh_L1-L2 | added_connective | How should multiple added connectives in one line be recorded? | Used a semicolon to separate the added connectives pending agreement on the recording format. |
| xiariannantingxinda_zh_L2 | 月 | Does the conventional association with homesickness apply to a serene moon image? | Retained Serene as the contextual tone but left symbolism_lost empty because the conventional association is uncertain within the aligned English line. |
| xiariannantingxinda_zh_L3 | 散发 | Should a bodily action be treated as an independent image? | Retained it as a BORDERLINE image because it contributes to the sensory experience of the scene. |
| xiariannantingxinda_zh_L4 | 轩 | Should an object that only establishes the scene receive a contextual tone? | Removed Serene in both languages because the window primarily establishes the setting. |
| xiariannantingxinda_zh_L5 | 荷风 / 香气 | Should two related sensory images be combined into one synesthetic image? | Retained separate Tactile and Olfactory realizations according to Section 1. |
| xiariannantingxinda_zh_L5 | 荷风 / 香气 | How should modifiers transferred between two images in translation be classified? | Retained both outcomes because the lotus reference is preserved elsewhere in the same source line. |
| xiariannantingxinda_zh_L6 | 竹露 | How should an image be matched when its components are expressed separately in the translation? | Provisionally retained Retained and recorded the separately expressed bamboo reference and the added leaf detail in the note. |
| xiariannantingxinda_zh_L6 | 清响 | Should the metaphorical rendering of a natural sound as music be classified as Specified or Substituted? | Provisionally retained Substituted because the sound is represented through a different concept. |
| xiariannantingxinda_zh_L7 | 鸣琴 | Can a sound that is intended but not actually produced be annotated as Auditory? | Removed the sensory modality in both languages because the musical performance is hypothetical rather than directly experienced. |
| xiariannantingxinda_zh_L7 | 琴 | Does the instrument itself carry loneliness or does the emotion arise from the absence of an understanding friend? | Removed contextual_tone because the instrument does not independently express loneliness. |
| xiariannantingxinda_zh_L7 | 琴 | How should conventional associations that are not emotional tones be recorded? | Left conventional_connotation empty and retained the SYMBOL note describing spiritual communication. |
| xiariannantingxinda_zh_L7 | 琴 / lute | Can the following English line be used to recover the symbolism of the instrument? | Changed symbolism_lost to true because the symbolic association is not recoverable from the aligned English line alone. |
| xiariannantingxinda_zh_L8 | 知音 | Should an absent person with an allusive meaning count as an image? | Retained it as a BORDERLINE image with an empty sensory_modality. |
| xiariannantingxinda_zh_L8 | 知音 | Can a symbolic concept expressed through an explanatory clause be classified as Explicated? | Provisionally retained Explicated because the translation directly conveys the idea of being understood. |
| xiariannantingxinda_zh_L8 | symbolism_lost / symbolism_explained | How should partial preservation of symbolic meaning and loss of cultural allusion be represented? | Retained false for symbolism_lost and true for symbolism_explained because mutual understanding remains explicit although the historical allusion is absent. |
| xiariannantingxinda_zh_L9 | 故人 | Can the direct object of longing be classified as a conventional symbol? | Changed symbolism to NoSymbolism because the old friend directly names the object of longing. |
| xiariannantingxinda_zh_L9 | sensory_modality | Should an absent friend who is remembered receive a visual modality? | Left sensory_modality empty because the friend is remembered rather than directly perceived. |
| xiariannantingxinda_zh_L10 | 梦想 | Should 梦 and 梦想 share the same image_id? | Retained meng provisionally because both refer to dream experiences in their poetic contexts. |
| xiariannantingxinda_en_L10 | contextual_tone | Should the English dream image inherit the nostalgic tone of the Chinese image? | Chose Anxious independently because the English wording suggests unrest while recognizing Nostalgic as another possible value. |
| xiariannantingxinda_zh_L7-L8 | emotional turn | Should the emotional turn be placed at the desire to play music or at the realization that no understanding friend is present? | Retained L8 as the emotional turn and updated the description to acknowledge the preparatory role of L7. |

### BORDERLINE items

- jingyesi_zh_L4 — 故乡: A place evoked through memory.
- shangshanzaoxing_zh_L2 — 客: May function as the narrative subject rather than an independent image.
- shangshanzaoxing_zh_L2 — 故乡: A place evoked through memory.
- shangshanzaoxing_zh_L7 — 杜陵: A geographical place name associated with memory.
- shangshanzaoxing_zh_L7 — 梦: An imagined experience introducing a dream scene.
- fengqiaoyebo_zh_L3 — 姑苏: A geographical place name establishing the spatial setting.
- fengqiaoyebo_zh_L3 — 寒山寺: A named temple establishing the source of the bell sound.
- xiariannantingxinda_zh_L3 — 散发: A bodily action rather than an independent object.
- xiariannantingxinda_zh_L8 — 知音: An absent person with an allusive meaning.
- xiariannantingxinda_zh_L10 — 梦想: An imagined experience without explicit sensory details.

## LLM (prompt v1)

| Where | Item | Problem | Choice |
|-------|------|---------|--------|
| | | | |

## Missing tone values

List any tone you needed that is not in the provisional list (`codebook.md` section 6), with the line where you needed it.

- Puzzled / Wondering: jingyesi_en_L2 ("Could there have been a frost already?"), a question with surprise rather than any of the eight tones
- Longing for a beloved person (相思): xiangsi_zh_L4 and xiangsi_en_L4 (此物最相思; "a symbol of our love"). Nostalgic covers home and the past, not a person. Cells left empty (annotator B, main annotation).
- Lingering farewell (惜别): huanghelousong_zh_L3 (孤帆远影, 碧空) and huanghelousong_zh_L4 (长江, 天际). Commentaries call the farewell lingering but not sad, so Lonely and Grieving are too strong. Cells left empty (annotator B, main annotation).
- Wistful regret for passing spring (惜春): chunxiao_zh_L4 and chunxiao_en_L4 (花, "blossoms"). Grieving used as the nearest value, with a note that the feeling is milder (annotator B, main annotation).
- Ironic / satirical: guohuaqinggong_zh_L3 (妃子笑). The consort smiles, but the poem satirises her and the emperor; Joyful would misread the line. Cell left empty (B, adjudication of group 3).

## Annotator B, main annotation (groups 1 and 2)

Poems: 登高, 春望, 月夜忆舍弟, 相思 (group 1, with A); 山居秋暝, 鸟鸣涧, 竹里馆, 春晓, 江雪, 黄鹤楼送孟浩然之广陵 (group 2, with C). Files: `extraction/annotation/annotator-B/`.

**AI help.** Every row was drafted by Claude (LLM) from codebook v0.3 and published commentaries on each poem, then checked and decided row by row by B; hence `annotation_method=HumanVerified`. All judgments below were discussed with the LLM.

| Where | Item | Problem | Choice |
|-------|------|---------|--------|
| yueyeyishedi_zh_L1, zhulikuan_zh_L3, jiangxue_zh_L1, jiangxue_zh_L2 | 人, 人, 鸟, 人踪 | Things named only to say they are absent (断人行, 人不知, 鸟飞绝, 人踪灭). `presence` has no value for "absent" (Perceived, Remembered, Imagined) | Annotated as BORDERLINE, presence left as default; to decide with open decisions 1 and 9 |
| chunwang_zh_L1 | juxtaposition_broken | The English joins the two clauses with *though*, a concessive conjunction; section 8 lists only prepositions of place or time, verbs on an image, and new participants | `true`, with a BORDERLINE note |
| shanjuqiuming_zh_L1 | 空山新雨后 | 后 states a time relation between the two images but is not in the list of locative words (section 8) | Connected; note on 新雨 |
| yueyeyishedi_en_L3 | frost | "the dews tonight will be frost": a new noun that exists because of 露, or a rendering of 白 | Added, BORDERLINE (depends on 露); 露 -> the dews is Retained |
| yueyeyishedi_zh_L4 | emotional turn | The feeling is stated as a judgement (月是故乡明), not with a feeling word | Turn marked (first appearance) |
| chunxiao_zh_L3, jiangxue_zh_L4, huanghelousong_zh_L3 | 风雨声, 寒江雪, 孤帆远影 | Modifier or coordinate structure? 风雨声 is the sound of wind and rain (modifier); 寒江雪 and 孤帆远影 read both ways | One image each (section 1: when unsure, do not split); BORDERLINE on 寒江雪 and 孤帆远影 |
| xiangsi_zh_L1-L4, chunxiao_zh_L4 | 红豆, 南国, 枝, 花 | No 思, 忆, 梦 or 欲 in the line, but the things are not in front of the speaker (the south he is not in; flowers he has not seen fall) | `PRESENCE: Imagined` |
| huanghelousong_zh_L3 | emotional turn | No feeling word in the poem, but the feeling changes from a bright send-off to lingering farewell | Turn marked (change of quality) |
| Group 3 adjudication (yongliu_zh_L4, yeyujibei_zh_L2, guohuaqinggong_zh_L2) | label_zh of compounds | Codebook section 2 gives the head word as label (风, 雨, 门), but `symbolism` is recorded on the label, so 春风 and 秋风 would share one value | Proposed rule: a compound with a fixed, recognised association that the head word lacks keeps the whole word as label (春风, 夜雨, 千门); modifiers of number, season, colour, size, material or place do not. To apply to B's 孤舟, 孤帆, 空山 and to confirm at the meeting |

### BORDERLINE items (main annotation, B)

- denggao_zh_L5 — 客: the poet as a wanderer (person).
- denggao_zh_L6 — 多病: bodily state.
- denggao_en_L3 — waterfall (Added): appears only in a simile.
- denggao_en_L8 — dust (Added): may render 浊.
- chunwang_zh_L1 — 国: abstract noun (B: not an image).
- chunwang_zh_L6 — 家书: object of a wish.
- yueyeyishedi_zh_L1 — 人: absent person.
- yueyeyishedi_en_L3 — frost (Added): depends on 露.
- yueyeyishedi_zh_L4 — 故乡: place thought of.
- yueyeyishedi_zh_L5 — 弟: persons thought of.
- yueyeyishedi_zh_L6 — 家: abstract and negated.
- yueyeyishedi_zh_L7 — 书: named in a statement.
- yueyeyishedi_zh_L8 — 兵: abstract.
- xiangsi_zh_L1 — 南国: place name.
- xiangsi_zh_L3 — 君: the addressee.
- xiangsi_zh_L4 — 此物: refers back to 红豆.
- shanjuqiuming_zh_L2 — 天气: abstract, felt as coolness.
- shanjuqiuming_zh_L8 — 王孙: person (the poet himself), with an allusion.
- zhulikuan_zh_L3 — 人: absent person.
- chunxiao_zh_L1 — 眠: bodily state (B: may be only the action of sleeping).
- jiangxue_zh_L1 — 鸟: absent.
- jiangxue_zh_L2 — 人踪: absent.
- jiangxue_zh_L4 — 寒江雪: modifier or coordinate.
- huanghelousong_zh_L1 — 黄鹤楼: place name.
- huanghelousong_zh_L2 — 扬州: place name.
- huanghelousong_zh_L3 — 孤帆远影: modifier or coordinate.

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
