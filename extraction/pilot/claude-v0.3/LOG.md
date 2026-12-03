# Notes on the Claude draft (codebook v0.3)

All rows are `LLMDrafted`, annotator `claude`. Every judgment was made by an AI assistant. This draft is **not** an independent human annotation. It is `claude-v0.2` re-annotated with codebook v0.3; the four poems are the same. B and C were annotated under v0.2 and have not been redone, so differences between this draft and theirs mix real disagreement with the rule change.

English texts come from `extraction/source-translations/` (local only). The CSV tables quote at most 8 words.

## What changed from claude-v0.2

| Item | Change | Rule |
|------|--------|------|
| 梦 (商山早行 L7), 梦想 (夏日南亭 L10) | removed; no rendering | dream words are not images (1) |
| 知音 (夏日南亭 L8) | removed; no rendering | allusion word (1) |
| 愁眠 (枫桥夜泊 L2) | removed; its Omitted rendering is gone | the v0.2 draft kept it, but codebook section 1 already listed 愁(眠) as not an image: an error of the draft |
| 晨, 夜半, 中宵 | not annotated (the v0.2 draft did not have them) | time words (1) |
| 凫雁 | split into 凫 and 雁; 凫 → "ducks" Generalized, 雁 Omitted | coordinate structure (1) |
| 江枫 | one image, label 枫, outcome Retained (the shadows are Added separately) | modifier structure (1, 2) |
| 铎 | 征铎, `zhengduo` | the modifier fixes the sense (2) |
| 姑苏 | 姑苏城, `gusucheng` | proper name as written in the line (2) |
| shadows, fisherman (枫桥夜泊 L2) | two Added images (`yingzi`, `yufu`); shadows is BORDERLINE | 7.2 questions 3 and 4 |
| 茅店 → small inn, 杜陵 → Duling Tomb, 清响 → music | Explicated, Explicated, Specified | pilot decisions in 7.1 |
| 客船 → my boat | Retained → Explicated | possessive added (7.2 question 2) |
| 故乡 → home | stays Retained | pilot decision in 7.1 |
| `presence` | written as `PRESENCE:` in `note` for 故乡 (×2), 杜陵, 故人 (Remembered); 凫, 雁, 回塘, 鸣琴 (Imagined) | 5.1 |
| 江枫渔火对愁眠 | `connection_mode` Juxtaposed; line rendering `juxtaposition_broken=true` (under; with) | 8 |
| 商山早行 L3, L4 | `juxtaposition_broken=false` (only *and*) | 8 |
| 商山早行 turn | L2, not L7; the L7 line rendering is replaced by one for L2 | 8 |
| 商山早行 L7 | `connection_mode` empty (one annotated image left) | 8 |

Allusion recorded for the log (no image row exists for it): `ALLUSION: 知音, Bo Ya and Zhong Ziqi` on 夏日南亭 L8. English: "who here would understand" (the story is not told).

## Rule problems found while re-annotating

| Where | Item | Problem | My choice |
|-------|------|---------|-----------|
| 枫桥夜泊 L3 | 姑苏城 `presence` | Default is Perceived, but the speaker does not see the city; the line only locates the temple | Perceived (no word in the line points elsewhere). BORDERLINE place name |
| 枫桥夜泊 L2 | shadows | A noun that exists because of the maples; Added (7.2 question 4) or part of the English phrase for 江枫? | Added, BORDERLINE |
| 商山早行 L8 | 雁 | 雁 is a strong conventional symbol (homesickness, letters). Here it is a plain pond scene | `symbolism` left empty, not judged. If judged ConventionalSymbol, `symbolism_lost` would be true |
| 商山早行 L8 | 凫 → ducks | Generalized (wild duck → duck) or Retained (凫 is usually glossed "duck") | Generalized; adjacent Retained |
| 夏日南亭 L4 | 轩 → window | 轩 is a veranda or a lattice window; Substituted or Retained | Substituted, as in the v0.2 draft (B and C chose Retained). Not covered by a v0.3 decision |
| 夏日南亭 L3 | 散发 modality | Bodily (felt from inside) or Visual (the loosened hair) | Bodily, as before (C chose Visual) |
| 夏日南亭 L7 | 鸣琴 modality | The playing is wished for, not heard | Auditory with `PRESENCE: Imagined`, instead of empty |
| 枫桥夜泊 L1 | 霜满天 modality | No word for cold in the line | Tactile in Chinese, Visual in English, as before. Not settled by v0.3 |
| all | tone | Unchanged from the v0.2 draft; no tone rule was changed | |

## What this draft cannot tell you

- It is the Claude draft only. The agreement figures in `extraction/compare_pilot.py` compare it with B and C, who used v0.2.
- Several v0.3 decisions were taken from the B/C disagreements (茅店, 杜陵, 清响, 故乡). That this draft now agrees with more of the others is partly circular.
- `conventional_connotation` and `symbolism` are filled sparingly (see the v0.2 log), so symbolism agreement rests on a few images.
