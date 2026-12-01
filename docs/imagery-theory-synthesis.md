# Imagery in Tang Poetry and Its English Translations: Theory Synthesis and Annotation Scheme

Status: draft v0.1. Working language is English; Chinese terms are given in parentheses.
Purpose: fix which parts of the imagery (意象) theory become formal labels in the ontology, and where each label comes from. Following the KRKE principle of *selective formalization*, only what a competency question needs is formalized (see `competency-questions.md`).

## 1. Sources

| ID | Source | Used for |
|----|--------|----------|
| S1 | Zhou Lina, Hong Liang, Gao Ziyang. 唐诗知识图谱的构建及其智能知识服务设计 [Construction of a knowledge graph of Tang poetry and design of intelligent knowledge services]. *图书情报工作* 2019, 63(2): 24-33. | Ontology patterns and pipeline |
| S2 | Yuan Xingpei (袁行霈). *中国诗歌艺术研究* [Studies in the Art of Chinese Poetry]. Essays 《中国古典诗歌的多义性》 (book pp. 3-22), 《中国古典诗歌的意境》 (pp. 23-48), 《中国古典诗歌的意象》 (pp. 50-64). | Definition and classification of imagery |
| S3 | Sun Shaozhen (孙绍振). 中国古典诗歌的意象和意脉——评袁行霈古典诗学观念和文本解读 [Imagery and emotional thread in classical Chinese poetry: a critique of Yuan Xingpei]. *文艺争鸣* 2015(5): 24-40. | Critique of S2; 意脉; contextual meaning |

Notes on use:
- S2 was read from a scanned copy through machine OCR. Quotations must be checked against the printed book before they are cited. The edition and publisher still have to be confirmed from the book's front matter (S3's footnotes give Peking University Press, 2009).
- S3 is a polemical critique of S2, not a neutral survey. Where they disagree (section 3), the ontology keeps both positions as separate labels so the disagreement can be tested on data.
- S3's statements about Pound's Imagism and Vorticism are second-hand. Check Pound's own texts before citing them.

## 2. The theory line (condensed)

1. **Language level (言).** Poetic language "deforms" ordinary language. Chinese has no inflection and allows connectives to be dropped, so images can be placed side by side and the poem becomes dense and ambiguous (S2, S3).
2. **What an image is (象 / 意象).** S2: an image is an objective object (物象) fused with the poet's feeling and aesthetic taste, "an objective object into which subjective feeling is fused". S3: an image is not an object; feeling and the object's properties are *transformed* together ("形质俱变"), and images include persons, the poet's own self, non-visual senses and bodily states. The object is the starting point in S2 and only one ingredient in S3.
3. **How an image means.**
   - S2: meaning is deposited by repeated use (情韵义), including conventional symbols (象征义) such as 东篱 or 杜鹃. Conventional symbols depend on national tradition. A personal symbol can become conventional.
   - S3: repetition alone does not fix meaning. The tone of 白日 changes with the poet's feeling. Repetition without renewal produces cliché.
4. **How images combine (意象组合).** S2: images are juxtaposed without connectives. Their relation is deliberately left open. Beneath the surface they are linked by a hidden thread ("峰断云连"), by emotion, repetition, imagination, 比/兴 and parallelism (对偶). S3 adds that images in a cluster must be consistent in kind and degree.
5. **The emotional thread (意脉).** S3's main addition. Feeling moves and turns. The thread runs under the image cluster and often follows an emotional logic that overrides rational logic ("无理而妙": stretching of space and time, reversal of the senses, violation of logic).
6. **The whole (意境).** S2: the world of imagination that results when feeling and scene fuse; "境生于象而超乎象", an image is a drop and the 意境 is the cloud. S3: the whole is more than the sum of its parts, and without 意脉 the 意境 is "隔".
7. **East-West comparison points** (mostly S2 and S3):
   - Imagism uses the image to restrain emotion; Chinese imagery is the basis of lyric emotion (S3: "意象抒情"). S2 adds that Imagism was itself shaped by Chinese poetry (Pound's *Cathay*, 1915).
   - Static, instantaneous image (early Imagism) versus dynamic image (Pound's Vorticism, 1914) (S3, to verify).
   - Languages with tense, number and strict syntax versus a language that drops connectives. S3 compares the Chinese "flowing couplet" (流水对) with English enjambment.
   - Symbolic conventions differ by nation (S2).
   - S2 reports that Pound's translations contain mistranslations and additions of meaning (they were made from Fenollosa's notes via Japanese).

## 3. Where S2 and S3 agree and differ

| Topic | S2 (Yuan) | S3 (Sun) | How the ontology handles it |
|-------|-----------|----------|------------------------------|
| Image = object + feeling | Yes, the object is the base | Yes, but the object is not the base; feeling transforms it | Both an object-side and a feeling-side property on each realization |
| Classifying images | By source of the object, five types | Classifying by object is wrong (rice vs. wine); images also include persons, self, senses | Keep Yuan's five types as a coarse index only; add sensory modality (S3) |
| Fixed meaning through repetition | Yes (情韵义, conventional symbols) | No; meaning depends on context | **Two separate properties**: `conventionalConnotation` on the concept, `contextualTone` on the realization. Their difference is queryable |
| Link between images | Juxtaposition, open relation; hidden thread mentioned | The thread (意脉) must be a separate category; relation is not arbitrary | Record connection mode and, where the annotator sees one, an emotional turn |
| Relation to Imagism | Chinese imagery is richer; Imagism is shallow | Yuan's picture of Imagism is outdated (static); Chinese imagery is dynamic | Not formalized; discussed in prose |

## 4. Annotation scheme (what becomes a label)

Level names follow the ontology sketch: `Image` (language-neutral concept), `ImageRealization` (a concrete expression in one text), `Line`, `ImageRendering` (what happens to a source realization in one translation).

### 4.1 Labels on `Image` (concept)

| Property | Values | Source | Notes |
|----------|--------|--------|-------|
| `referentCategory` | Natural, Social, HumanBodyOrMind, Artifact, Imagined, Person | S2 (first five), S3 (Person, because 渔翁 and 伊人 are images) | Coarse index only |
| `symbolism` | None, Conventional, Personal | S2 | Conventional = shared tradition (东篱, 杜鹃); Personal = one poet's own |
| `allusionSource` | free text or link | S2 (新亭), S3 (用事) | Optional |
| `conventionalConnotation` | controlled tone list (see below) | S2 (情韵义) | The traditional association, as claimed by S2 |

### 4.2 Labels on `ImageRealization` (in a specific text)

| Property | Values | Source | Notes |
|----------|--------|--------|-------|
| `surfaceForm` | text with language tag | project | e.g. "明月"@zh |
| `sensoryModality` | Visual, Auditory, Olfactory, Tactile, Gustatory, Synesthetic, Bodily | S3 | 暗香 = Olfactory; 清辉玉臂寒 = Visual + Tactile |
| `presentationMode` | Descriptive, Narrative, Metaphoric, Symbolic | S2 | Descriptive = static (孤舟); Narrative = dynamic (云破月来) |
| `contextualTone` | controlled tone list | S3 | The tone *in this text*, set by the annotator |
| `inLine` | link to `Line` | project | |

Tone list: a first set is needed before annotation starts (for example: desolate, lonely, serene, lofty, joyful, anxious, nostalgic, grieving). Derive it from the pilot poems and freeze it after the first round, because it is the most subjective label.

### 4.3 Labels on `Line` or couplet

| Property | Values | Source | Notes |
|----------|--------|--------|-------|
| `connectionMode` | Juxtaposed, Connected | S2 | Whether connectives link the images |
| `connectingDevice` | Parallelism, Bi (比), Xing (兴), Repetition, EmotionalThread, None | S2 (S3 for EmotionalThread) | Multiple values allowed |
| `hasEmotionalTurn` | boolean + short free-text description | S3 | e.g. 《秋夕》: from playful to brooding |
| `paradoxicalLogic` | None, SpaceTimeStretch, SenseReversal, LogicViolation | S3 (无理而妙) | |
| `hasParallelism` | boolean | S2 | 对仗 |

### 4.4 Labels for translations

| Class or property | Description | Source |
|-------------------|-------------|--------|
| `Translation` | An expression of the poem. The project uses one translation per poem (cn-poetry.com), recorded with `dcterms:source` (web address) and `dcterms:license` (CC BY-NC 4.0). `translator` is recorded where known (two pages name one; many others appear to be Witter Bynner's, to be confirmed), with the basis in `translator_basis`; `year` is optional; `derivedFrom` (e.g. Pound from Fenollosa's notes) is kept for future work | S1 (the "version" node), S2 (Pound's route) |
| `Line alignsTo Line` | Alignment of translation lines to source lines | project |
| `ImageRendering` | One node per source image per translation: `sourceRealization`, `inTranslation`, `outcome`, optional `targetRealization` | project |

`outcome` values: Retained, Substituted, Omitted, Added (no source realization, only a target), Explicated (the image is kept but glossed or made explicit), Generalized, Specified.

Facets, recorded when the outcome is not a plain Retained:
- On `ImageRendering`: `symbolismLost`, `symbolismExplained`.
- On `LineRendering` (a separate node, because these describe a line or couplet, not one image): `juxtapositionBroken` (with `addedConnective`), `turnLost`, `parallelismLost`.
- Modality shifts and tone shifts are **not stored**. They are derived by comparing `sensoryModality` and `contextualTone` of the source and target realizations, so they cannot disagree with them.

Important: these outcome and facet values are **the project's own derivation** from the theory above. The sources do not discuss translation (apart from S2's remarks on Pound). They must be defined and tested on a pilot set before being treated as settled. An omitted image has no target text, so the outcome is stored on `ImageRendering`, not on the target realization.

### 4.5 Provenance

Each annotation records the annotator, the method (Manual, LLMDrafted, HumanVerified) and a confidence note. This follows the hybrid workflow in the KRKE methods notes and the weakness of S1, which reports no evaluation.

## 5. What is reused from S1 and what is dropped

| Reused | Dropped |
|--------|---------|
| Poem-as-work with version nodes carrying source and author (S1 figure 2) | Spatiotemporal experience model, calendar conversion, place-name history (figure 3) |
| Chain Image -> Mood (意境) -> Emotion / Theme (figure 1) | Poet-to-poet citation graph, kinship, office, friendship relations |
| `rdfs:subClassOf` hierarchy for genre and meter | Forgery inference between versions |
| Pipeline: acquisition, extraction, fusion (disambiguation, coreference, linking), RDF storage | Trajectory maps, gStore, Q&A platform |
| External links for persons and places (CBDB, Wikidata) | Biographical attributes beyond name and dynasty |

## 6. Not formalized (kept as discussion)

Yuan's five-way classification of "implied meaning" (双关/情韵/象征/深层/言外) as a logical scheme, which S3 shows is not parallel and overlaps; Zen stages and 理趣; the relation of poetry to painting; style (风格) as a level; reader response (熟稔感, 向往感, 超越感) from S2; Piaget-style schemas.

## 7. Open issues

1. Confirm the bibliographic details of S2 and re-check all quotations against the print.
2. Verify the Pound and Imagism statements in S2 and S3 against primary sources.
3. Fix the tone list on the pilot set.
4. **Decided:** the English text is the one translation per poem on cn-poetry.com (most pages do not name the translator, two do: Xu Yuan-chong, Kiang Kanghu; many others appear to be Witter Bynner's *The Jade Mountain*, 1929, to be confirmed against the book). Check that each pilot poem is available there and keep the credit line when quoting. S2's remarks on *Cathay* and Pound are kept as background, not as data.
5. Decide whether image concepts are linked to WordNet or Wikidata, and what to do with images that have no counterpart in English.
6. Measure inter-annotator agreement on a sample, at least for `contextualTone`, `hasEmotionalTurn` and `outcome`.
