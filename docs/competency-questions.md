# Competency Questions (draft v0.1)

Project: imagery in Tang poems and their English translations.
These questions define the scope of the ontology. If a label in `imagery-theory-synthesis.md` supports no question here, it should be dropped. If a question cannot be answered with the labels there, the scheme needs a new label.

Priority: **Core** = must be answerable in the first version; **Stretch** = answer if time allows.
Sources in brackets refer to S1 (Zhou et al. 2019), S2 (Yuan Xingpei), S3 (Sun Shaozhen), see the synthesis file.

## Group A. What happens to images in translation

| ID | Question | Needs | Priority |
|----|----------|-------|----------|
| A1 | Which source images are omitted in the translation, and how many per poem? | `ImageRendering.outcome` = Omitted | Core |
| A2 | Which images are substituted by a different English image, and by what? | outcome = Substituted, `targetRealization.surfaceForm` | Core |
| A3 | Which English images were added that have no counterpart in the Chinese text? | outcome = Added (S2: Pound adds meaning) | Core |
| A4 | For a given concept (e.g. 月), which English words does the translation use across different poems? | `Image` -> realizations in translations | Core |
| A5 | Are images that are explained or glossed more often conventional symbols than plain images? | outcome = Explicated, `Image.symbolism` | Stretch |

## B. Sensory modality and tone

| ID | Question | Needs | Priority |
|----|----------|-------|----------|
| B1 | Do translations change the sensory modality of an image (e.g. smell rendered as sight)? | `sensoryModality` on source and target realizations (shift is derived) [S3: 暗香] | Core |
| B2 | Which tone shifts occur between source and translation, and are they more frequent for some images? | `contextualTone` on source and target realizations (shift is derived) [S3] | Core |
| B3 | For images with a traditional connotation (S2), how often does the contextual tone in the Chinese text differ from it? | `conventionalConnotation` vs `contextualTone` | Stretch (tests the S2/S3 disagreement) |
| B4 | Is a translation more likely to keep the tone than the surface word, or the reverse? | outcome and the derived tone shift together | Stretch |

## C. Symbols and cultural conventions

| ID | Question | Needs | Priority |
|----|----------|-------|----------|
| C1 | Which conventional or personal symbols lose their symbolic force in translation? | `symbolism`, facet `symbolismLost` [S2] | Core |
| C2 | Which symbols are explained in the translation (note, gloss, added words)? | facet `symbolismExplained` | Core |
| C3 | ~~Do translators from different periods treat the same conventional symbol differently?~~ | Dropped: one translation per poem. Future work if more translations are added. | Future work |

## D. Structure: juxtaposition, thread, parallelism

| ID | Question | Needs | Priority |
|----|----------|-------|----------|
| D1 | In which lines are juxtaposed images joined by an English connective, and which connective? | `connectionMode`, `LineRendering.juxtapositionBroken` and `addedConnective` [S2] | Core |
| D2 | Which emotional turns in the Chinese poem are kept, weakened or lost in each translation? | `hasEmotionalTurn`, `LineRendering.turnLost` [S3] | Core |
| D3 | Which paradoxical-logic lines (无理而妙) are rationalized in translation? | `paradoxicalLogic` on the line, plus a line-level note of rationalization (no property yet) [S3] | Stretch |
| D4 | Is parallelism kept in translation, and does keeping it correlate with keeping the images? | `hasParallelism`, `LineRendering.parallelismLost` [S2] | Stretch |
| D5 | Does image density (images per line) differ between source and translation? | count of realizations per line | Stretch |

## E. Poets and poems

| ID | Question | Needs | Priority |
|----|----------|-------|----------|
| E1 | Which images recur across a poet's poems (a poet's image group, S2), and does the translation render them consistently? | `Image` linked to poet via poem; `ImageRendering` | Stretch |
| E2 | ~~Which translation derives from another, and do derived translations share the same omissions?~~ | Dropped: one translation per poem. `derivedFrom` stays in the ontology for future work [S2: Pound via Fenollosa]. | Future work |
| E3 | Which source poems have the highest number of non-Retained renderings? | counts over `ImageRendering` | Core |

## Pilot corpus (proposal, to be confirmed)

Choose poems that the theory sources themselves analyze, so every annotation has a documented rationale. Candidates and what they test:

| Poem | Why it is useful |
|------|------------------|
| 静夜思 (Li Bai) | Core image 月/霜; S3 notes the lines "can't be drawn", so the image is not only visual |
| 登高 (Du Fu) | Six images in one couplet, consistent in kind (S3); tests density and parallelism |
| 商山早行 (Wen Tingyun) | Juxtaposition without connectives (S2); sound + sight images |
| 过华清宫 (Du Mu) | Open relation between images; "无理而妙" (S2, S3) |
| 江雪 (Liu Zongyuan) | Person as image; stillness (S3) |
| 早发白帝城 (Li Bai) | Emotional turns and sense shifts (S3) |
| 秋夕 (Du Mu) | Playful-to-brooding turn; symbolism of the fan (S3) |

Decided: the English text comes from one source, cn-poetry.com, with one translation per poem (CC BY-NC 4.0: credit the site, no commercial use; store the web address in `dcterms:source` and the licence in `dcterms:license`). Most pages do not name the translator; two do (Xu Yuan-chong, Kiang Kanghu) and many others appear to be Witter Bynner's (*The Jade Mountain*, 1929; to be confirmed). The translator is recorded per poem in `data/translations.csv`; comparing translators is not a research question, but the translator is reported as a factor when results are discussed. Because there is only one translation per poem, use more poems (5-8) instead of more translations. Not yet decided: which poems exactly (check each is on cn-poetry.com), and who annotates.

### Availability on cn-poetry.com (checked 2026-11-30)

All seven first-round poems are on the site. URL path is `https://www.cn-poetry.com/<poet>/<slug>/`.

| Poem | Site title | Path |
|------|-----------|------|
| 静夜思 | Thoughts in the Silent Night | `li-bai/thoughts-in-the-silent-night` |
| 登高 | A Long Climb ( Climbing High ) | `du-fu/a-long-climb-climbing-high` |
| 商山早行 | Early Departure at Shang Mountain | `wen-tingyun/early-departure-at-shang-mountain` |
| 过华清宫 | The Spring Palace I (过华清宫绝句·其一; only poem I of three is the pilot poem) | `du-mu/the-spring-palace-i` |
| 江雪 | River-snow | `liu-zongyuan/river-snow` |
| 早发白帝城 | Early Departure from Baidi City | `li-bai/early-departure-from-baidi-city` |
| 秋夕 | In the Autumn Night | `du-mu/in-the-autumn-night` |

Supplementary poems, also found on the site (images they add that the first seven lack). With the first seven this makes the **20-poem pilot set** (7 + 13):

| Poem | Path | Adds |
|------|------|------|
| 春晓 | `meng-haoran/a-spring-morning` | 啼鸟 (auditory), 风雨, 花落, 春 |
| 夜雨寄北 | `li-shangyin/note-on-a-rainy-night-to-a-friend-in-the-north` | 雨, 秋池, 烛 (again), repetition as connecting device |
| 相思 | `wang-wei/lovesickness` | 红豆 (conventional symbol) |
| 春望 | `du-fu/a-spring-view` | 草木, 花溅泪, 鸟惊心 (personification), 烽火, 家书; war and society |
| 蝉 (李商隐) | `li-shangyin/a-cicada` | 蝉 as the poet's personal symbol, 蝉声, 五更, 碧树, 泛梗, 故园; the page names the translator (Xu Yuan-chong) |
| 鸟鸣涧 | `wang-wei/birds-calling-in-the-ravine` | 桂花, 山鸟, 春涧; sound against silence |
| 山居秋暝 | `wang-wei/an-autumn-evening-in-the-mountains` | 松, 清泉, 竹, 浣女, 莲, 渔舟; parallelism |
| 竹里馆 | `wang-wei/in-a-retreat-among-bamboos` | 幽篁, 琴, 长啸; 月 again |
| 咏柳 | `he-zhizhang/an-ode-to-the-willow` | 柳 (metaphoric presentation) |
| 黄鹤楼送孟浩然之广陵 | `li-bai/a-farewell-to-meng-haoran-on-his-way-to-yangzhou` | 烟花, 孤帆, 长江; farewell |
| 枫桥夜泊 | `zhang-ji/a-night-mooring-near-maple-bridge` | 乌啼, 江枫, 渔火, 寒山寺钟声 (sound reaching the boat), 愁眠; 月/霜 again |
| 月夜忆舍弟 | `du-fu/remembering-my-brothers-on-a-moonlight-night` | 戍鼓, 雁 (conventional symbol), 露, 月是故乡明; frontier war, family |
| 夏日南亭怀辛大 | `meng-haoran/thinking-of-xin-in-south-pavilion-on-a-summers-day` | 荷风送香气 (**olfactory**), 竹露滴清响 (auditory), 池月, 鸣琴, 知音 (allusion); the page names the translator (Kiang Kanghu) |

Careful: the site's "Deer Enclosure" (`wang-wei/deer-enclosure`) is 木兰柴, not 鹿柴. Check the Chinese text on each page before use. Reserve candidates seen on the site (not in the set): 虞世南《蝉》 (`yu-shinan/to-the-cicada`), 客中行 (`li-bai/while-journeying`), 渭城曲 (`wang-wei/a-song-at-weicheng`), 凉州词二首·其一 (`wang-han/a-song-of-liangzhou`), and frontier, wine and Zen poems: 关山月 (`li-bai/the-moon-at-the-fortified-pass`), 将进酒 (`li-bai/invitation-to-wine`), 山中问答 (`li-bai/question-and-answer-in-the-mountains`).

Licence note: the site footer states CC BY-NC 4.0, but its Copyright page says translations are "curated and refined" by the editorial team "unless otherwise stated", and the site has not confirmed where they come from. Its Translators page names Witter Bynner, Kiang Kanghu, Arthur Waley and Herbert A. Giles as sources. A translator credit on a page is recorded, not a reason to drop the poem. Treat all translations as still under copyright, so the full English texts stay in a git-ignored local folder and the repository holds only links and short quotations.

## Sketch queries

Assumed prefixes: `ex:` project vocabulary, `poem:` instances. Names are provisional and follow the synthesis file. The schema shown earlier in the conversation attached the outcome to the target realization; here it is attached to `ImageRendering`, because an omitted image has no target.

A1: omitted images per poem

```sparql
PREFIX ex: <https://example.org/imagery#>
SELECT ?poem (COUNT(?r) AS ?omitted)
WHERE {
  ?r a ex:ImageRendering ;
     ex:outcome ex:Omitted ;
     ex:sourceRealization ?s .
  ?s ex:inLine ?l .
  ?text ex:hasLine ?l .
  ?poem ex:hasText ?text .
}
GROUP BY ?poem
ORDER BY DESC(?omitted)
```

B1: modality shifts (derived by comparing the source and target realizations; nothing extra is stored)

```sparql
PREFIX ex: <https://example.org/imagery#>
SELECT ?image ?from ?to
WHERE {
  ?r a ex:ImageRendering ;
     ex:sourceRealization ?s ;
     ex:targetRealization ?t .
  ?s ex:realizesImage ?image ; ex:sensoryModality ?from .
  ?t ex:sensoryModality ?to .
  FILTER(?from != ?to)
}
```

D2: emotional turns, kept or lost (turns are line-level, so they use `LineRendering`)

```sparql
PREFIX ex: <https://example.org/imagery#>
SELECT ?line ?lost
WHERE {
  ?l ex:hasEmotionalTurn true ; ex:text ?line .
  ?lr a ex:LineRendering ; ex:sourceLine ?l ; ex:turnLost ?lost .
}
```

The queries are kept as files in `queries/` (A1, B1, B2, B3, D1, D2), together with four negative queries (N1-N4) that check data quality. `python3 test/run_queries.py` runs them against the draft ontology and an invented test file in `test/`. The test data are not research data. The SPARQL shown here is a copy; the files in `queries/` are the authoritative versions.

## Design points raised by these questions

1. **Decided:** turns, connectives and parallelism belong to lines or couplets, so they sit on a separate `LineRendering` class next to `ImageRendering` (see `ontology/imagery.ttl`).
2. D5 and E3 are counts. They can be computed with SPARQL and need no extra properties.
3. B3 compares two claims from the sources. It is only meaningful if the tone list is applied the same way to both the conventional and the contextual property.
4. Questions A5, B4, D3, D4 and E1 can be postponed (C3 and E2 are dropped) without changing the core design.
