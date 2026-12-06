# Case: 竹里馆 — In a Retreat Among Bamboos

## Case status

Decision:
- [ ] Keep
- [ ] Replace
- [ ] Modify

Why this poem is in the pilot set (which theory source analyzes it, and what it tests):

This poem tests the relationship between visual imagery, auditory imagery, bodily states, and contextual tone. It also examines conventional symbolism, image substitution, omission, and explication in English translation. These aspects relate to the theoretical frameworks of S2 and S3.

---

## Poem

- Poet: Wang Wei (王维)
- Source edition of the Chinese text: cn-poetry.com; printed edition not verified.
- Genre and meter: Five-character quatrain (五言绝句).

| Line | Chinese text |
|------|--------------|
| 1 | 独坐幽篁里 |
| 2 | 弹琴复长啸 |
| 3 | 深林人不知 |
| 4 | 明月来相照 |

## Translations used

| ID | Translator | Year | Edition | Public domain? |
|----|-----------|------|---------|----------------|
| zhulikuan_en | Unknown | Unknown | cn-poetry.com, In a Retreat Among Bamboos | Unconfirmed |

Only short quotations and line references are used because the translator and copyright status have not been confirmed.

## Images (source text)

| Line | Surface form | Image concept | Referent category | Sensory modality | Presentation mode | Contextual tone | Symbolism |
|------|--------------|---------------|------------------|-----------------|-------------------|-----------------|-----------|
| 1 | 独坐 | zuo | HumanBodyOrMind | Visual | | Serene | NoSymbolism |
| 1 | 幽篁 | zhu | Natural | Visual | | Serene | ConventionalSymbol |
| 2 | 弹琴 | qin | Artifact | Auditory | | Serene | ConventionalSymbol |
| 2 | 长啸 | xiao | HumanBodyOrMind | Auditory | | Serene | |
| 3 | 深林 | lin | Natural | Visual | | Serene | NoSymbolism |
| 3 | 人 | ren | PersonFigure | | | Serene | NoSymbolism |
| 4 | 明月 | yue | Natural | Visual | | Serene | ConventionalSymbol |

Notes on difficult decisions (for example when the tone depends on context):

- BORDERLINE: 独坐 is treated as an independent bodily image.
- 幽篁 is normalized to the image concept zhu.
- 弹琴 is classified as Auditory because the action foregrounds musical sound.
- BORDERLINE: 长啸 is treated as an independent auditory image.
- BORDERLINE: 人 refers to people who are not physically present in the scene. Its sensory modality is left blank.
- The contextual tone is classified as Serene rather than Lonely because solitude is presented as peaceful and self-sufficient.
- The moon functions as a companion within the poetic context rather than necessarily expressing homesickness.

## Line-level features

| Line | Connection mode | Connecting device | Emotional turn? | Paradoxical logic | Parallelism? |
|------|-----------------|-------------------|-----------------|-------------------|--------------|
| 1 | Connected | | false | | |
| 2 | Connected | | false | | |
| 3 | Juxtaposed | | false | | |
| 4 | | | false | | |

## What happens in each translation

| Translation | Source image | Outcome | Target expression | Notes (modality, tone, symbolism) |
|-------------|--------------|---------|-------------------|-----------------------------------|
| zhulikuan_en | 独坐 (L1) | Substituted | Leaning alone | The sitting posture is replaced by leaning. |
| zhulikuan_en | 幽篁 (L1) | Retained | close bamboos | The bamboo image is retained. |
| zhulikuan_en | 弹琴 (L2) | Substituted | playing my lute | The Chinese qin is replaced by a lute. |
| zhulikuan_en | 长啸 (L2) | Substituted | humming a song | The form and intensity of the vocal sound change. |
| zhulikuan_en | 深林 (L3) | Omitted | | The forest image has no direct counterpart in the aligned English line. |
| zhulikuan_en | 人 (L3) | Retained | anyone | The reference to other people is retained. |
| zhulikuan_en | 明月 (L4) | Explicated | the bright moon | The expression my comrade explicitly presents the moon as a companion. |

Line-level renderings (juxtaposition broken, added connective, turn lost, parallelism lost):

- L3: juxtaposition_broken is left blank.
- L3: added_connective is left blank.
- BORDERLINE: The forest image is omitted, so the original juxtaposition cannot be assessed as retained or explicitly connected.
- No emotional turn is annotated in the source text.
- Parallelism loss is not assessed.

## Interpretive function

The poem constructs an atmosphere of peaceful solitude through natural imagery, bodily states, and sound. The combination of bamboo, music, vocal expression, forest, and moonlight creates a coherent contextual tone.

S2 provides a framework for examining conventional symbolism and the construction of poetic atmosphere through the combination of images.

S3 supports the inclusion of bodily states and non-visual sensory experiences as imagery. Its emphasis on contextual meaning also helps distinguish peaceful solitude from loneliness and conventional associations from contextual tone.

The translation changes the bodily posture, musical instrument, and vocal expression while maintaining the overall serene atmosphere. The explicit presentation of the moon as a companion strengthens a relationship that is implicit in the Chinese text.

These theoretical frameworks are applied to this case; direct analysis of this poem by S2 or S3 has not been verified.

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
- outcome
- symbolismLost
- symbolismExplained
- juxtapositionBroken

The case raises questions about the boundaries of image concepts, particularly bodily states, auditory actions, and absent human figures.

It also tests how the ontology represents conceptual substitutions while maintaining alignment between source and target realizations, and how line-level features should be assessed when an image is omitted.

## Annotation provenance

- Method (manual, LLM-drafted, human-verified): Manual
- Annotator: C
- Open questions:
  - Should 独坐 be treated as an independent image realization?
  - Should its sensory modality be Visual or Bodily?
  - Should 长啸 be treated as an independent auditory image?
  - Should 人 and anyone be annotated when the people are not physically present?
  - Should the contextual tone be Serene or Lonely?
  - Should leaning, lute, and humming use separate image concepts or reuse the source image IDs?
  - Should the translation of 琴 as lute be classified as Substituted or Generalized?
  - Should 深林 be considered Omitted despite the bamboo imagery in L1?
  - Should the personification of the moon be classified as Explicated or Retained?
  - Can symbolismLost and symbolismExplained be determined reliably?
  - How should juxtapositionBroken be assessed when one of the source images is omitted?
  - Should the poem ID zhulikuan be corrected to zhuliguan after all annotations have been merged?
