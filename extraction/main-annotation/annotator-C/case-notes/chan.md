# Case: 蝉 — A Cicada

## Case status

Decision:
- [ ] Keep
- [ ] Replace
- [ ] Modify

Why this poem is in the pilot set (which theory source analyzes it, and what it tests):

This poem tests conventional symbolism, metaphorical imagery, bodily states, auditory imagery, and emotional transitions. It also examines the distinction between the conventional meaning of an image and its contextual meaning, particularly the association between the cicada and personal integrity.

The case draws on the theoretical frameworks of S2 and S3.

---

## Poem

- Poet: Li Shangyin (李商隐)
- Source edition of the Chinese text: cn-poetry.com; printed edition not verified.
- Genre and meter: Five-character regulated verse (五言律诗).

| Line | Chinese text |
|------|--------------|
| 1 | 本以高难饱 |
| 2 | 徒劳恨费声 |
| 3 | 五更疏欲断 |
| 4 | 一树碧无情 |
| 5 | 薄宦梗犹泛 |
| 6 | 故园芜已平 |
| 7 | 烦君最相警 |
| 8 | 我亦举家清 |

## Translations used

| ID | Translator | Year | Edition | Public domain? |
|----|-----------|------|---------|----------------|
| chan_en | Xu Yuan-chong (许渊冲), according to website attribution | Unknown | cn-poetry.com, A Cicada; printed edition unverified | Unconfirmed |

Only quote translation text in full if it is in the public domain. Otherwise use short quotations and line references.

## Images (source text)

| Line | Surface form | Image concept | Referent category | Sensory modality | Presentation mode | Contextual tone | Symbolism |
|------|--------------|---------------|-------------------|------------------|-------------------|-----------------|-----------|
| 1 | 难饱 | jie | HumanBodyOrMind | Bodily | | Grieving | NoSymbolism |
| 2 | 声 | sheng | Natural | Auditory | | Grieving | NoSymbolism |
| 4 | 一树 | shu | Natural | Visual | | | |
| 5 | 梗 | geng | Natural | Visual | | Lonely | |
| 6 | 故园 | guyuan | Social | Visual | | Nostalgic | NoSymbolism |
| 6 | 芜 | wu | Natural | Visual | | Desolate | |
| 7 | 君 | chan | Natural | | | Grieving | ConventionalSymbol |
| 8 | 我 | ren | PersonFigure | | | Grieving | NoSymbolism |
| 8 | 举家 | jia | Social | | | Grieving | NoSymbolism |

Notes on difficult decisions (for example when the tone depends on context):

- BORDERLINE: 难饱 is treated as an internal bodily state.
- 声 is classified as Auditory.
- L3 describes the weakening sound of the cicada but does not contain an explicitly repeated image noun. No separate source realization is currently annotated.
- The contextual tone of 一树 is left blank because indifference is expressed through personification.
- BORDERLINE: 梗 metaphorically represents the unsettled life of the poetic speaker.
- PRESENCE: 故园 and 芜 are treated as imagined rather than directly perceived images.
- BORDERLINE: 君 is a pronominal reference to the cicada rather than an explicit image noun.
- SYMBOL: The cicada has a conventional association with integrity.
- BORDERLINE: 我 represents the poetic speaker.
- BORDERLINE: 举家 refers to the household as a social unit rather than a physical building.
- The distinction between personal integrity and material poverty remains important for interpreting the poem.

## Line-level features

| Line | Connection mode | Connecting device | Emotional turn? | Paradoxical logic | Parallelism? |
|------|-----------------|-------------------|-----------------|-------------------|--------------|
| 1 | | | false | | |
| 2 | | | false | | |
| 3 | | | false | | |
| 4 | | | false | | |
| 5 | | | true | | |
| 6 | Connected | | false | | |
| 7 | | | false | | |
| 8 | Connected | | false | | |

## What happens in each translation

| Translation | Source image | Outcome | Target expression | Notes (modality, tone, symbolism) |
|-------------|--------------|---------|-------------------|-----------------------------------|
| chan_en | 难饱 (L1) | Retained | hungry | The bodily state is retained. |
| chan_en | 声 (L2) | Specified | sung | General sound is specified as singing. |
| chan_en | No source realization | Added | breath (L3) | BORDERLINE: A bodily expression may represent the weakening cicada sound. |
| chan_en | 一树 (L4) | Retained | trees | The singular image becomes plural. |
| chan_en | 梗 (L5) | Substituted | driftwood | The physical referent changes while the metaphor of drifting remains. |
| chan_en | 故园 (L6) | Substituted | garden | The home image is rendered as a garden. |
| chan_en | 芜 (L6) | Retained | weeds | The vegetation image is retained. |
| chan_en | 君 (L7) | Retained | you | The pronominal reference is retained. Symbolism is not recoverable from the aligned line alone. |
| chan_en | 我 (L8) | Retained | I (L7) | BORDERLINE: Cross-line alignment of the poetic speaker. |
| chan_en | 举家 (L8) | Omitted | | The household has no explicit counterpart. |

Line-level renderings (juxtaposition broken, added connective, turn lost, parallelism lost):

- L5: turn_lost = false.
- The transition from the suffering of the cicada to the personal experience of the poetic speaker is retained.
- BORDERLINE: A change in the subject of description may not necessarily constitute an emotional turn.
- Juxtaposition loss is not assessed because no source line is classified as Juxtaposed.
- Parallelism loss is not assessed.

## Interpretive function

The poem establishes a relationship between the cicada and the poetic speaker through shared experiences of suffering, isolation, poverty, and moral integrity.

The conventional association of the cicada with integrity interacts with its contextual representation as a suffering creature. The poem develops this relationship through bodily experience, sound, natural imagery, and autobiographical reflection.

S2 (Yuan Xingpei) provides a framework for examining the conventional symbolism of the cicada and the relationship between objective images and subjective feeling.

S3 (Sun Shaozhen) provides a framework for examining bodily states, non-visual sensory experience, contextual meaning, and the emotional thread connecting the cicada with the poetic speaker.

The translation largely preserves this relationship but changes several physical referents and introduces an explicit bodily expression in L3.

For the rendering of 君 in L7, symbolism_lost is provisionally marked true and symbolism_explained is marked false because the conventional association with integrity is not independently recoverable from the aligned English line.

However, purity is explicitly expressed elsewhere in the translation. The line-level annotation therefore does not imply that the symbolic meaning of the cicada is lost throughout the entire poem.

The theoretical frameworks of S2 and S3 are applied provisionally. Direct analysis of this poem by either source has not been verified.

## Function in the ontology

This case exercises the following classes:

- Image
- ImageRealization
- Translation
- Line
- ImageRendering
- LineRendering

Relevant properties include:

- referentCategory
- symbolism
- conventionalConnotation
- sensoryModality
- contextualTone
- connectionMode
- hasEmotionalTurn
- turnDescription
- outcome
- symbolismLost
- symbolismExplained
- sourceRealization
- targetRealization
- turnLost

The case raises questions about how an image concept should be represented when it appears through pronominal reference rather than through an explicit noun.

It also tests the distinction between conventional symbolism at the concept level and contextual meaning at the realization level.

The current controlled vocabulary does not directly represent integrity as a conventional connotation. This association is therefore recorded in an annotation note rather than through an unsupported controlled value.

A further issue concerns the difference between line-level symbolism assessment and the symbolic meaning constructed across the whole poem.

The case also tests cross-line alignment, metaphorical substitution, and the distinction between genuinely added imagery and the explicit realization of implicit source imagery.

## Annotation provenance

- Method (manual, LLM-drafted, human-verified): Manual
- Annotator: C
- Open questions:
  - Should 难饱 be treated as an independent bodily image?
  - Should 声 be treated as an independent concept or as a sensory manifestation of the cicada?
  - Should 疏欲断 receive a separate auditory realization?
  - Should breath be classified as Added or as a rendering of the implicit source sound?
  - Should the contextual tone of 一树 remain blank?
  - Should 梗 be classified as a conventional or personal symbol?
  - Should 梗 be classified as Visual when it functions metaphorically?
  - Should the rendering of 梗 as driftwood be classified as Substituted?
  - Should 故园 be classified as Imagined or Remembered in terms of presence?
  - Should the rendering of 故园 as garden be classified as Substituted or Specified?
  - Should 君 be annotated as a realization of chan?
  - Should implicit cicada references in earlier lines also be annotated?
  - Should the ontology provide a controlled value for integrity?
  - Should symbolismLost be assessed only on the aligned target line or across a larger textual context?
  - Should the cross-line alignment between 我 and I be retained?
  - Should 举家 be classified as an independent social image?
  - Should jia represent a household rather than a physical home?
  - Does the transition in L5 constitute an emotional turn or only a change in descriptive focus?
  - Should the parallelism of the regulated verse be formally annotated?
  - Can the website attribution to Xu Yuan-chong be confirmed against a printed edition?
