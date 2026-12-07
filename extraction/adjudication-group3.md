# Adjudication of Group 3 (A + C; B adjudicates)

Poems: chan, yeyujibei, yongliu, guohuaqinggong, qiuxi, zaofabaidicheng.

Adjudicator: B (HAOPU YIN). Each decision follows codebook v0.3 (section 1: the two-part image test, the BORDERLINE group, modifier vs coordinate structure) and the meaning of the poem; it does not follow B's own annotation habits. Sections follow `extraction/main-annotation-differences.md` (Group 3). `·` means not annotated. Decisions were discussed with an LLM (Claude) and decided by B.

Data: A in `extraction/pilot/annotator-A/`, C in `extraction/main-annotation/annotator-C/`.

## 1. Images marked by one annotator only

| Line | Item | A | C | Decision | Reason |
|---|---|---|---|---|---|
| chan L1 | 难饱 | · | image (Bodily, BORDERLINE) | A: not an image | The line is a causal statement (本以高难饱: hungry because it lives high); the hunger is the poet's projection of his own poverty, not part of a scene (test 2) |
| chan L2 | 声 | · | image (Auditory) | C: image | The cicada's cry, a sound with its own noun; it is part of the scene (L3 goes on describing it) |
| chan L5 | 薄宦 | image (BORDERLINE) | · | C: not an image | A low official post is a status that cannot be pictured (test 1); it does not evoke a scene (the scene is 梗犹泛, the drifting twig) |
| chan L7 | 君 | · | image (the cicada, BORDERLINE) | C: image | 君 is the cicada, addressed by the poet as it warns him; the only place where the cicada itself is on the page |
| chan L8 | 我; 举家 | · | images (BORDERLINE) | A: not images | The line is a statement about the poet's condition (我亦举家清: my whole family is poor too); no scene is shown (test 2); 举家 cannot be pictured (test 1) |
| yeyujibei L1 | 君 | · | image (BORDERLINE, Remembered) | C: image, BORDERLINE | The absent addressee, a person only thought of: listed as BORDERLINE in section 1 |
| yeyujibei L2, L4 | 巴山 | separate image | inside 巴山夜雨 (label 雨) | C: one image 雨 | 巴山 only says where the rain falls and has no role of its own (the subject of 涨秋池 is the rain): modifier structure, one image |
| yongliu L2 | 万条 | image | · | A: image | The countless willow branches are the subject, with their own verb (垂下); 绿丝绦 is the metaphor; each has its own place in the line |
| qiuxi L4 | 牵牛 | separate image (with 织女) | one image 牵牛织女星 | A: two images (牵牛, 织女) | Two stars, joinable with 和 and each in its own place on either side of the Milky Way; the poem's meaning rests on their separation: coordinate structure |
| zaofabaidicheng L3 | 两岸 | · | image | A: not a separate image | 两岸 only says where the ape cries come from (两岸的猿声 keeps the meaning) and has no role of its own: modifier structure, part of 猿声 |

### Points raised for B's own annotation (groups 1 and 2), to check later

- jiangxue L1 千山鸟飞绝 and zhulikuan L3 深林人不知 have the same structure as 两岸猿声: B annotated 千山 and 深林 as separate images. By the modifier test they may be modifiers.
- Under the label rule adopted in section 2 (compounds with a fixed association keep the whole word), check B's labels for 孤舟 (jiangxue L3, now 舟), 孤帆 (huanghelousong L3, now 帆) and 空山 (shanjuqiuming L1, now 山).

## 2. Aligned images: label and surface form

Rules applied (codebook section 2): `surface_form` is the shortest unit in the line that holds the head word and the modifiers fused with it; `label_zh` is the head word alone, and must be a word that is in the line.

**Rule adopted by B for this adjudication (to confirm at the meeting).** A compound keeps the **whole word as its label** when the compound itself has a fixed, recognised association in classical poetry that the head word alone does not have: 春风 (spring wind: warmth, renewal) is not just 风; 夜雨 (night rain: loneliness, longing) is not just 雨; 千门 (the many gates: the imperial palace) is not just 门. A modifier that only gives number, season, colour, size, material or place (一树, 秋池, 银烛, 小扇, 彩云, 万重山) does not count, and the head word is the label. Where the association belongs to the head word itself (扇 in autumn: the abandoned palace lady; 萤: desolation), the label stays the head word and the association goes into `symbolism` (section 6). Reason: `symbolism` is recorded on the label, so 春风 and 秋风 under one label 风 could not carry their different associations.

| Line | A surface / label | C surface / label | Decision (surface / label) | Reason |
|---|---|---|---|---|
| chan L4 | 树 / 树 | 一树 / 树 | C: 一树 / 树 | 一 (the whole tree) is a modifier fused with 树 |
| yeyujibei L2 | 夜雨 / 夜雨 | 巴山夜雨 / 雨 | other: 巴山夜雨 / 夜雨 | Surface as in section 1 (巴山 is a modifier); label 夜雨 by the fixed-association rule |
| yeyujibei L2 | 秋池 / 秋池 | 秋池 / 池 | C: 秋池 / 池 | 秋 is a season modifier; no fixed association of the compound |
| yeyujibei L3 | 西窗烛 / 西窗烛 | 西窗烛 / 烛 | C: 西窗烛 / 烛 | 西窗 says where the candle is; the idiom 剪烛西窗 comes from this poem, so it is not taken as a prior fixed association |
| yeyujibei L4 | 夜雨 / 夜雨 | 巴山夜雨 / 雨 | other: 巴山夜雨 / 夜雨 | As L2 |
| yongliu L1 | 树 / 树 | 一树 / 柳 | C surface, A label: 一树 / 树 | 一 is a modifier; 柳 is not in the line (only in the title) |
| yongliu L2 | 绿丝绦 / 绿丝绦 | 绿丝绦 / 丝绦 | C: 绿丝绦 / 丝绦 | 绿 is a colour modifier |
| yongliu L3 | 细叶 / 细叶 | 细叶 / 叶 | C: 细叶 / 叶 | 细 is an adjective |
| yongliu L4 | 春风 / 春风 | 春风 / 风 | A: 春风 / 春风 | Fixed association (warmth, renewal); here the spring wind is the scissors that shape the leaves |
| guohuaqinggong L1 | 绣 / 绣 | 绣成堆 / 锦绣 | A: 绣 / 绣 | 成堆 is the predicate, not a modifier; 锦绣 is not in the line |
| guohuaqinggong L2 | 山顶 / 山顶 | 山顶 / 山 | A: 山顶 / 山顶 | What is seen is the hilltop; 顶 alone is not a usable head word |
| guohuaqinggong L2 | 门 / 门 | 千门 / 门 | other: 千门 / 千门 | 千 is fused in the surface; 千门 (千门万户) is a fixed term for the imperial palace, here the gates of 华清宫 |
| guohuaqinggong L3 | 红尘 / 红尘 | 红尘 / 尘 | C: 红尘 / 尘 | Literal dust raised by the horse; the fixed sense of 红尘 (the human world) is not used here |
| guohuaqinggong L3 | 骑 / 骑 | 一骑 / 骑者 | C surface, A label: 一骑 / 骑 | 一 is fused (one horseman); 骑者 is not in the line |
| qiuxi L1 | 银烛 / 银烛 | 银烛 / 烛 | C: 银烛 / 烛 | 银 is a modifier |
| qiuxi L2 | 轻罗小扇 / 轻罗小扇 | 轻罗小扇 / 扇 | C: 轻罗小扇 / 扇 | Material and size modifiers; the association of the autumn fan belongs to 扇 (section 6) |
| qiuxi L2 | 流萤 / 流萤 | 流萤 / 萤 | C: 流萤 / 萤 | 流 is a modifier; the association of fireflies belongs to 萤 (section 6) |
| qiuxi L3 | 天阶 / 天阶 | 天阶 / 阶 | C: 天阶 / 阶 | 天 says these are palace steps; still steps |
| qiuxi L4 | 织女 / 织女 | 牵牛织女星 / 牵牛织女星 | A: 牵牛, 织女 | Two images, as decided in section 1 |
| zaofabaidicheng L1 | 彩云 / 彩云 | 彩云 / 云 | C: 彩云 / 云 | Colour modifier; dawn clouds, no fixed association used here |
| zaofabaidicheng L4 | 万重山 / 万重山 | 万重山 / 山 | C: 万重山 / 山 | 万重 is a modifier |
| zaofabaidicheng L4 | 轻舟 / 轻舟 | 轻舟 / 舟 | C: 轻舟 / 舟 | 轻 is a modifier |

## 3. Chinese realizations: modality, tone, presence, BORDERLINE

| Line | Image | Field | A | C | Decision | Reason |
|---|---|---|---|---|---|---|
| chan L4 | 树 | tone | Desolate | · | A: Desolate | The line gives the tree a feeling (一树碧无情: green and indifferent while the cicada's cry fades); the image is not neutral |
| chan L5 | 梗 | BORDERLINE | · | yes | C: BORDERLINE | The drifting stalk is the vehicle of a metaphor for the poet's career; other vehicles (剪刀, 绣, 水, 绿丝绦) are flagged the same way |
| chan L6 | 故园 | modality | · | Visual | C: Visual | 芜已平 pictures the garden overgrown; when a scene is pictured, modality is judged as usual |
| chan L6 | 故园 | presence | Remembered | Imagined | A: Remembered | The home garden is a place the poet knew before |
| chan L6 | 芜 | presence | Remembered | Imagined | C: Imagined | The weeds are the poet's guess at the garden's present state; he has not seen them |
| chan L6 | 故园 | BORDERLINE | yes | · | A: BORDERLINE | A place only thought of: listed as BORDERLINE in section 1 |
| yeyujibei L2 | 夜雨 | modality | Auditory | Visual | A: Auditory | Rain at night is met mainly as sound; the swelling pool is pictured from it |
| yeyujibei L2 | 秋池 | tone | Desolate | Lonely | C: Lonely | The swelling pool carries the loneliness of the traveller far from home (commentaries: the lonely sojourn in the night rain) |
| yeyujibei L3 | 西窗烛 | tone | Nostalgic | Joyful | A: Nostalgic | The trimmed candle is the longed-for reunion at home, seen from exile; the core is longing. alt Joyful |
| yeyujibei L4 | 夜雨 | modality | Auditory | · | C: empty | In the imagined future the rain is only talked about, not perceived: an image only thought of has no modality |
| yongliu L2 | 绿丝绦 | BORDERLINE | · | yes | C: BORDERLINE | Vehicle of a metaphor (the branches as green silk ribbons) |
| yongliu L4 | 剪刀 | tone | · | Joyful | A: empty | The scissors are only the vehicle of the simile and carry no feeling of their own |
| guohuaqinggong L1 | 长安 | BORDERLINE | · | yes | C: BORDERLINE | Place name: listed as BORDERLINE in section 1 |
| guohuaqinggong L2-L4 | 门, 红尘, 妃子, 骑, 荔枝 | presence | Imagined | Perceived | A: Imagined | A historical scene decades before the poet passed the palace; he did not see it and pictures it (PRESENCE?: Remembered, as A wrote) |
| guohuaqinggong L3 | 妃子 | tone | · | Joyful | A: empty | The consort smiles, but the poem's feeling is satire and indignation; Joyful would read it the wrong way. The tone list has no ironic value: logged as a missing tone |
| guohuaqinggong L4 | 荔枝 | BORDERLINE | · | yes | A: no BORDERLINE | A fruit that can be pictured; it belongs to none of the BORDERLINE groups |
| qiuxi L1 | 秋光 | BORDERLINE | · | yes | A: no BORDERLINE | A word that names a visible scene is an image even when it also tells the time (section 1: 晓色, 落日) |
| qiuxi L3 | 夜色, 天阶, 水 | tone | Desolate | Lonely | A: Desolate | The images carry the chill of the scene (凉如水; commentaries: the court's favour as cold as ice); loneliness is the woman's state. alt Lonely |
| zaofabaidicheng L1 | 白帝 | BORDERLINE | · | yes | C: BORDERLINE | Place name |
| zaofabaidicheng L2 | 江陵 | presence | Imagined | Perceived | A: Imagined | The destination, named but not pictured |
| zaofabaidicheng L3 | 猿声 | tone | Lofty | Joyful | C: Joyful | Written on release from exile; commentaries read the poem as light and joyful, and the ape cries as no longer mournful here |
| zaofabaidicheng L3 | 猿声 | BORDERLINE | · | yes | A: no BORDERLINE | The ape cry is clearly an image; whether its mournful association is used is a symbolism question (section 6), not a BORDERLINE one |
| zaofabaidicheng L4 | 万重山 | tone | Lofty | Joyful | C: Joyful | The light boat passing the mountains carries the joy of the journey. alt Lofty |

## 4. English counterparts: modality, tone, presence

The English side is judged from the English text alone (codebook section 6).

| Line | Image | Field | A | C | Decision | Reason |
|---|---|---|---|---|---|---|
| chan L4 | 树 | tone_en | Desolate | · | A: Desolate | "the green indifferent trees": the English keeps the indifference |
| chan L6 | 故园 | modality_en | · | Visual | C: Visual | "my garden fill with weeds": the garden is pictured |
| chan L6 | 故园 | presence_en | Remembered | Imagined | A: Remembered | The speaker has drifted away (L5); the garden is a place he knew |
| chan L6 | 芜 | presence_en | Remembered | Imagined | C: Imagined | He has not seen the weeds; he knows or guesses the garden's present state |
| yeyujibei L2 | 夜雨 | modality_en | Auditory | Visual | C: Visual | The English turns the line into a dream ("I dream of ... pools brimming all night with the rain"): what is pictured is the brimming pools, not the sound of rain |
| yeyujibei L2 | 秋池 | tone_en | Desolate | Lonely | C: Lonely | No bleak scene in the English; the speaker dreams of the other's mountains and pools: longing far from home. alt Nostalgic |
| yeyujibei L3 | 西窗烛 | tone_en | Nostalgic | Joyful | A: Nostalgic | "when shall we be trimming wicks again": longing for the reunion, as in the source |
| yeyujibei L4 | 夜雨 | modality_en | Auditory | · | A: Auditory | Unlike the source, the English pictures a scene ("hearing your voice again, all night in the rain"): the rain is heard |
| yongliu L4 | 剪刀 | tone_en | · | Joyful | A: empty | Only the vehicle of the simile, as in the source |
| guohuaqinggong L1 | 绣 | tone_en | Joyful | · | C: empty | "the hill's paved with brocade in piles" only describes; no feeling is stated (the source is empty too) |
| guohuaqinggong L2-L4 | 门, 红尘, 妃子, 骑, 荔枝 | presence_en | Imagined | Perceived | A: Imagined | The English narrates past events in the past tense (opened, raised, won, died); the speaker did not see them |
| guohuaqinggong L3 | 妃子 | tone_en | · | Joyful | A: empty | The next line (steeds that died bringing her fruit) makes the satire plain; Joyful would misread it. Missing ironic tone, as in the source |
| qiuxi L1 | 秋光 | modality_en, presence_en | Visual, Perceived | · | C: no English counterpart | The English has only the adjective "bright" on the screen, no noun for the light: 秋光 is taken as omitted (section 5) |
| qiuxi L2 | 流萤 | tone_en | · | Lonely | A: empty | "Her little silk fan is for fireflies...." states no clear feeling |
| qiuxi L3 | 夜色 | modality_en, tone_en, presence_en | Visual, Desolate, Perceived | · | A: "the moon" renders 夜色 | 夜色凉如水 -> "cold in the moon": the chill of the night passes to the moonlight, so the moon renders 夜色 and is not an added image (section 5) |
| qiuxi L3 | 天阶 | tone_en | Desolate | Lonely | A: Desolate | "her staircase cold in the moon": the English states the chill |
| zaofabaidicheng L2 | 江陵 | presence_en | Imagined | Perceived | A: Imagined | The destination, not in view |
| zaofabaidicheng L3 | 猿声 | tone_en | Lofty | Joyful | C: Joyful | With the next line ("I've skiffed past myriads of mountains") the journey is a joyful one |
| zaofabaidicheng L4 | 万重山 | tone_en | Lofty | Joyful | C: Joyful | As L3. alt Lofty |
| zaofabaidicheng L4 | 轻舟 | modality_en | Visual | · | C: empty | The English has no noun for the boat, only the verb "skiffed"; the boat itself is not pictured |

## 5. Renderings: outcome and symbolism flags

Order of questions as in codebook section 7.1. Labels as decided in section 2; a part is not a kind (Substituted). Symbolism flags depend on the image-level `symbolism` set in section 6.

| Line | Image | Field | A | C | Decision | Reason |
|---|---|---|---|---|---|---|
| chan L4 | 树 | target_en | the green indifferent trees | green indifferent trees | either | Only the article differs; outcome Retained for both |
| chan L5 | 梗 -> (a piece of) driftwood | outcome | Retained | Substituted | A: Retained | 梗犹泛 is a bit of wood drifting on the water; driftwood is the same thing |
| chan L5 | 梗 | symbolism_lost / explained | · | · | other: false / false | 梗 is a conventional symbol of a drifting, unsettled life (section 6); the source line uses it (薄宦梗犹泛), and gone like a piece of driftwood keeps the sense without explaining it |
| chan L6 | 故园 -> my garden | outcome | Generalized | Substituted | other: Retained | 故园 is literally the home garden, and 芜已平 is about that garden; head word 园 = garden, same concept; my renders 故 (one's own home). garden is not broader. (If 故园 is read as homeland, the garden is a part of it: Substituted) |
| yeyujibei L2, L4 | 夜雨 | target_en | all night with / in the rain | the rain | C: the rain | Nearest head word; all night renders 夜 |
| yeyujibei L3 | 西窗烛 -> wicks | outcome | Generalized | Substituted | C: Substituted | A wick is a part of the candle, not a broader concept (a part is not a kind, as 花 -> petals); western window is rendered separately |
| yongliu L1 | 碧玉 | target_en | the green of jades | green of jades | either | Only the article differs |
| yongliu L1 | 树 -> willow | symbolism_lost / explained | · | true / false | A: empty | The label is 树 (section 2), which has no symbolism; the willow's association with parting belongs to the title, not to this line |
| yongliu L4 | 剪刀 -> the scissors' blades | outcome | Retained | Substituted | C: Substituted | The English head word is blades, a part of the scissors |
| yongliu L4 | 春风 | symbolism_lost / explained | false / false | · | A: false / false | Under the section 2 rule 春风 has a fixed association (renewal), so the flags are filled; the vernal winds that cut the leaves keep it |
| guohuaqinggong L2 | 千门 -> palace doors | outcome | Explicated | Specified | other: Retained | The label is 千门, the palace gates (section 2); palace doors is the same concept, and palace renders the palace sense of 千门, so it is not an added word |
| guohuaqinggong L3 | 妃子 -> fair mistress | outcome | Substituted | Generalized | A: Substituted | A mistress is not a broader kind of imperial consort: the consort holds a rank, the mistress is an unofficial lover; a different concept. fair is added |
| guohuaqinggong L4 | 荔枝 | symbolism_lost / explained | true / false | · | C: empty | The lychee carries a historical story (the consort's craving), which belongs in allusion_source, not a conventional symbol |
| qiuxi L1 | 秋光 -> bright | outcome | Generalized | Omitted | C: Omitted | Only an adjective of the screen is left (section 4) |
| qiuxi L1 | 画屏 -> chill bright screen | outcome | Retained | Generalized | A: Retained | 画 is a lost modifier, which does not change the outcome (section 7.1): note modifier lost: 画 |
| qiuxi L2 | 轻罗小扇 -> Her little silk fan | outcome | Explicated | Retained | A: Explicated | The possessive her is added (section 7.1) |
| qiuxi L2 | 扇 | symbolism_lost / explained | · | true / false | C: true / false | The autumn fan stands for the neglected woman (秋扇见捐); the palace woman holding a fan on an autumn night uses it; the English line does not let the reader recover it |
| qiuxi L2 | 流萤 | symbolism_lost / explained | true / false | · | A: true / false | Fireflies belong to desolate places (commentaries: their presence shows how bleak her life is); the line uses it; fireflies in the English carry no such sense |
| qiuxi L3 | 夜色 -> the moon | outcome | Substituted | Omitted | A: Substituted | As decided in section 4: the moon renders 夜色 |
| qiuxi L3 | 天阶 -> her staircase | outcome | Explicated | Generalized | A: Explicated | Head word 阶 = staircase, same concept; 天 is a lost modifier; her is added |
| qiuxi L4 | 织女 (牵牛) -> two stars parted | target_en | two stars parted | two stars | A | Two images, as decided in section 1 |
| zaofabaidicheng L1 | 彩云 | symbolism_lost / explained | false / false | · | C: empty | The label is 云 (section 2); dawn clouds here, no symbolism used |
| zaofabaidicheng L3 | 猿声 -> cries of monkeys | outcome | Substituted | Retained | A: Substituted | Apes and monkeys are sister concepts at the same level: ape cries -> monkey cries |
| zaofabaidicheng L3 | 猿声 | symbolism_lost / explained | false / false | · | A: false / false | The ape cry is a conventional symbol of grief, so the flags are filled; the source line does not use it either (a joyful journey), so nothing is lost |
| zaofabaidicheng L4 | 轻舟 -> I've skiffed | outcome | Specified | Retained | A: Specified | The label is 舟 (section 2); a skiff is a kind of boat, narrower; note that the English uses a verb |

## 6. Image-level attributes (`images.csv`)

Empty means not judged; NoSymbolism means judged, no symbolism. Wikidata IDs were checked against Wikidata (labels and descriptions) on 2026-12-07.

| Image | Field | A | C | Decision | Reason |
|---|---|---|---|---|---|
| 树 (chan), 芜, 西窗烛, 绣, 红尘, 银烛, 轻舟 | symbolism | NoSymbolism | · | A: NoSymbolism | C did not judge; in these poems they are only scenery or objects |
| 梗 | symbolism | NoSymbolism | · | other: ConventionalSymbol | 梗 (萍梗, 泛梗) is a conventional image of a drifting, unsettled life, and 薄宦梗犹泛 uses exactly that sense. connotation empty (not a tone); note `SYMBOL: an unsettled, drifting life (萍梗)`. Flags in section 5 |
| 碧玉 | symbolism | NoSymbolism | · | A: NoSymbolism | 碧玉妆成 says the tree looks as if dressed in green jade, i.e. it is lush and fine; no conventional symbol is used |
| 碧玉 | referent_category | Artifact | Natural | A: Artifact | 碧玉妆成 = dressed up in jade, i.e. jade ornaments, a made thing |
| 绿丝绦 | referent_category | Natural | Artifact | C: Artifact | The category follows what the word itself names: silk ribbons are made; the willow branches are only what they stand for in the metaphor |
| 树 (yongliu) | symbolism | NoSymbolism | ConventionalSymbol | A: NoSymbolism | The label is 树 (section 2), which has no symbolism; the willow's parting association belongs to the title |
| 春风 | symbolism / conventional_connotation | ConventionalSymbol / Joyful | · / · | A | Under the section 2 rule 春风 has a fixed association (warmth, renewal) |
| 荔枝 | symbolism | ConventionalSymbol | · | other: NoSymbolism | The lychee carries a historical story, not a conventional symbol (section 5) |
| 荔枝 | allusion_source | 《唐书·杨贵妃传》妃嗜荔枝，置骑传送 | · | A | The story of the consort's craving belongs here |
| 扇 (轻罗小扇) | symbolism | NoSymbolism | ConventionalSymbol | C: ConventionalSymbol | The autumn fan stands for the neglected woman (秋扇见捐). connotation empty (neglect is not in the tone list); note `SYMBOL: the neglected woman (秋扇见捐)` |
| 萤 (流萤) | symbolism / conventional_connotation | ConventionalSymbol / Desolate | NoSymbolism / · | A | Fireflies belong to desolate, deserted places |
| 云 (彩云) | symbolism | ConventionalSymbol | · | other: NoSymbolism | The label is 云 (section 2); here only the dawn clouds |
| 猿声 | symbolism / conventional_connotation | ConventionalSymbol / Grieving | · / · | A | The ape cry is a conventional symbol of grief (as for 猿 in 登高) |
| 树 | wikidata | Q10884 | · | A | tree |
| 芜 | wikidata | Q101879 | · | A | weed |
| 碧玉 | wikidata | Q201175 | · | other: Q175089 | Q201175 is jasper (a chalcedony mineral); 碧玉 in the poem is green jade, so Q175089 jade |
| 剪刀 | wikidata | Q40847 | · | A | scissors |
| 长安 | wikidata | Q6501000 | · | A | Chang'an, ancient capital |
| 千门 | wikidata | Q53060 | · | A | gate |
| 荔枝 | wikidata | Q13182 | · | A | Litchi chinensis |
| 烛 (银烛) | wikidata | Q12888135 | · | A | candle; fits the label 烛 |
| 画屏 | wikidata | Q1144689 | · | A | folding screen |
| 扇 (轻罗小扇) | wikidata | Q193220 | · | A | hand fan; fits the label 扇 |
| 萤 (流萤) | wikidata | Q25420 | · | A | Lampyridae, fireflies; fits the label 萤 |
| 水 | wikidata | Q283 | · | A | water |
| 牵牛 | wikidata | Q12975 | · | A | Altair |
| 织女 | wikidata | Q3427 | · | A | Vega |
| 白帝 | wikidata | Q803709 | · | A | Baidicheng |
| 云 (彩云) | wikidata | Q8074 | · | A | cloud; fits the label 云 |
| 江陵 | wikidata | Q1198838 | · | A | Jingzhou District: Tang 江陵 is today's Jingzhou (not Q1363632, the modern Jiangling County) |
| 舟 (轻舟) | wikidata | Q35872 | · | A | boat; fits the label 舟 |
| 万条 | wikidata | Q11162356 | · | A | twig |
| 天河 (English only) | wikidata | Q321 | · | A | Milky Way |
| 巴山 | wikidata | Q1156502 | · | drop | Q1156502 (Daba Mountains) is correct, but 巴山 is not a separate image (section 1) |

## 7. Added images

Judged with the four questions of section 7.2 (own noun that can be pictured alone; only a description of a source image; implied person with its own action; depends on another image).

| Line | English | A | C | Decision | Reason |
|---|---|---|---|---|---|
| chan L3 | broken indrawn breath | · | Added | C: Added | The source line has no image (五更 is a time word); the English turns the fading chirp into a breath, its own noun. ID huxi (呼吸), HumanBodyOrMind, NoSymbolism; Bodily, Grieving. Note `BORDERLINE: depends on 声` (L2) |
| yeyujibei L4 | your voice | · | Added | C: Added | The source has only the act 话 (talk); the English makes it a sound noun. Auditory, Nostalgic, `PRESENCE: Imagined` (a hoped-for future), as C wrote |
| yongliu L3 | tailor | · | Added | C: Added, plus `PRESENCE: Imagined` | The source has only 谁 (who); the English names the person as a noun with its own action (who's cut your leaves), question 3. He is only thought of in a question: modality empty, note starts with `PRESENCE: Imagined`. ID caifeng, PersonFigure, NoSymbolism |
| guohuaqinggong L1 | the hill | · | Added | C: Added | L1 does not name the mountain; the English names the hill (骊山) that the brocade covers, a thing that can be pictured alone. ID shan, Visual |
| guohuaqinggong L4 | steeds | · | Added | C: Added, plus `PRESENCE: Imagined` | No horse in the source L4; the English horses have their own action (died). PRESENCE as decided for the whole poem (section 3). ID ma, Natural, NoSymbolism. Note also: the English line changes the meaning (the source says no one knew the lychees were coming; the English says the horses died on the way) |
| qiuxi L3 | the moon | · | Added | A: not Added | Sections 4 and 5: the moon is the counterpart of 夜色 (Substituted), so it cannot be Added as well |
| qiuxi L4 | the River of Heaven | Added | Added | both: Added | No 天河 in the source; the English adds the river that parts the two stars. Note `BORDERLINE: depends on 牵牛/织女`. Visual, Lonely (both) |
| qiuxi L4 | the River of Heaven (image_id) | tianhe | yinhe | A: tianhe | River of Heaven is literally 天河 |
| qiuxi L4 | the River of Heaven (symbolism) | ConventionalSymbol | · | A: ConventionalSymbol | The river that parts the Cowherd and the Weaver Girl stands for separated lovers; connotation empty, note `SYMBOL: separated lovers`. Wikidata Q321 (checked, section 6) |

## 8. Line level

`connection_mode` is judged only between annotated images of the line (codebook section 8), so several decisions follow from the image list of section 1. Emotional turn: only a first stated feeling or a change of quality counts; a shift of focus does not.

| Line | Field | A | C | Decision | Reason |
|---|---|---|---|---|---|
| chan L5 | connection_mode | Connected | · | C: empty | 薄宦 is not an image (section 1); only 梗 is left |
| chan L5 / L7 | has_emotional_turn | L7 | L5 | A: L7 (disputable) | L2 恨费声 already states the feeling, and the first four lines are the poet's own (纪昀: 前四句写蝉，即自喻), so there is no first-appearance turn. L5 moves the focus from the cicada to the speaker with the same frustration and drifting: a shift of focus, not a turn. L7-L8 change the quality, from lament to the self-affirmation of 我亦举家清 (clean and poor, keeping himself pure). Add to turn_description: L5 shifts the focus from the cicada to the speaker. Another reading (no turn at all) is possible |
| chan L6 | connection_mode | Juxtaposed | Connected | A: Juxtaposed | No word states how 故园 and 芜 relate (已平 only describes 芜); compare the codebook example 人迹板桥霜 (the frost is on the bridge, but no word says so) |
| chan L6 | line_renderings | true / fill with | · | A | fill with relates the garden to the weeds |
| chan L7 | line_renderings | turn_lost false | · | A | I bless you for your true advice / To live as pure a life as yours keeps the turn to self-affirmation |
| chan L5 | line_renderings | · | turn_lost false | C: drop the row | L5 has no turn and is not Juxtaposed |
| chan L8 | connection_mode | · | Connected | A: empty | 我 and 举家 are not images (section 1) |
| yeyujibei L4 | connection_mode | Juxtaposed | · | C: empty | 巴山夜雨 is one image (section 1) |
| yeyujibei L4 | line_renderings | row present | · | C: drop the row | Not Juxtaposed and no turn |
| yongliu L2 | connection_mode | Connected | · | A: Connected | 万条 is an image (section 1); 垂下 relates 万条 to 绿丝绦 |
| guohuaqinggong L1 | connection_mode | Juxtaposed | Connected | C: Connected | Both images are arguments of 回望: 长安 is where the looking starts, 绣 is what is seen, so the verb states their spatial relation (the brocade-covered hill lies behind, seen from 长安). This differs from the codebook's 望 case, where the verb links an image to something that is not an image |
| guohuaqinggong L1 | line_renderings | row present (broken empty) | · | C: drop the row | Not Juxtaposed and no turn. (The English also omits 长安: from afar replaces it) |
| guohuaqinggong L2 | connection_mode | Juxtaposed | Connected | A: Juxtaposed | 顶 is part of the image 山顶, not an added locative word; 次第开 only describes the gates; same pattern as 人迹板桥霜 |
| guohuaqinggong L2 | line_renderings | true / on | · | A | on hilltops locates the doors |
| guohuaqinggong L3 | added_connective | raised; won | which; won | A: raised; won | The verb raised states the relation (the steed raises the dust); which is only a relative pronoun |
| qiuxi L4 | connection_mode | Juxtaposed | · | A: Juxtaposed | 牵牛 and 织女 are two images (section 1) with no word between them; 卧看 links the watcher, not an image, to the stars |
| qiuxi L4 | line_renderings | true / parted by | · | A | parted by the River of Heaven relates the two stars through the Added river |
| zaofabaidicheng L3 | connection_mode | · | Connected | A: empty | 两岸 is not a separate image (section 1); only 猿声 is left |

## 9. Check of the appendix and of one-annotator images

**Appendix (13 outcome disagreements):** all 13 are decided in section 5, and the decisions agree with sections 4 and 7 (the moon is Substituted for 夜色, not Added; parts are Substituted: wicks, blades; an added her is Explicated: fan, staircase).

**Images kept in section 1 that only one annotator marked:** their later fields were not in the difference report, so they are checked here.

| Line | Image | Field | Annotator's value | Decision | Reason |
|---|---|---|---|---|---|
| chan L2 | 声 -> sung | outcome | C: Specified | C: Specified | Singing is a kind of sound, narrower; the English uses a verb (as 轻舟 -> skiffed) |
| chan L7 | 君 -> you | outcome | C: Retained | C: Retained | Same referent, the cicada |
| chan L7 | 君 | symbolism_lost / explained | C: true / false | C: true / false | The source line uses the cicada's purity (警); your true advice alone does not let the reader recover it. Note: the English L8 (pure a life) states it, but the flags are judged on the aligned line |
| chan L7 | 君 | label_zh / image_id | C: 蝉 / chan | other: 君 / jun_cicada | label_zh must occur in the line; 蝉 is only in the title. The suffix separates it from the other 君 (as zhu_bamboo / zhu_islet) |
| yeyujibei L1 | 君 | label_zh / image_id | C: 人 / ren | other: 君 / jun_addressee | 人 is not in the line; a different referent from the cicada, hence its own ID |
| yeyujibei L1 | 君 -> You | outcome | C: Retained | C: Retained | Same referent, the addressee |
| yongliu L2 | 万条 -> Myriads of twigs | outcome | A: Retained | A: Retained | Same concept; the quantifier is kept |
| qiuxi L4 | 牵牛, 织女 -> two stars parted | outcome | A: Generalized (each) | A: Generalized | A named star becomes one of two stars, a broader concept |
| qiuxi L4 | 牵牛, 织女 | symbolism_lost / explained | A: false / true | A: false / true | parted by the River of Heaven states the legend of the separated lovers |

**Rows to delete:** every row that belongs to an item section 1 ruled out as an image goes, with its English realization and rendering: A's 薄宦 and 巴山; C's 难饱, 我, 举家 and 两岸. This includes C's English I in chan L7 (the counterpart of 我).

