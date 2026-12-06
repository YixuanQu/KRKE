# Case: 鸟鸣涧 — Birds Calling in the Ravine

## Case status

Decision:
- [ ] Keep
- [ ] Replace
- [ ] Modify

Why this poem is in the pilot set (which theory source analyzes it, and what it tests):

This poem tests the combination of visual and auditory imagery, the relationship between movement and stillness, and the distinction between conventional symbolism and contextual tone. It also examines whether implicit relationships between images become explicit in English translation. These aspects relate to S2 and S3.

---

## Poem

- Poet: Wang Wei (王维)
- Source edition of the Chinese text: cn-poetry.com; printed edition not verified.
- Genre and meter: Five-character quatrain (五言绝句).

| Line | Chinese text |
|------|--------------|
| 1 | 人闲桂花落 |
| 2 | 夜静春山空 |
| 3 | 月出惊山鸟 |
| 4 | 时鸣春涧中 |

## Translations used

| ID | Translator | Year | Edition | Public domain? |
|----|-----------|------|---------|----------------|
| niaomingjian_en | Unknown | Unknown | cn-poetry.com, Birds Calling in the Ravine | Unconfirmed |

Only short quotations and line references are used because the translator and copyright status have not been confirmed.

## Images (source text)

| Line | Surface form | Image concept | Referent category | Sensory modality | Presentation mode | Contextual tone | Symbolism |
|------|--------------|---------------|------------------|-----------------|-------------------|-----------------|-----------|
| 1 | 人 | ren | PersonFigure | Visual | | Serene | NoSymbolism |
| 1 | 桂花 | guihua | Natural | Visual | | Serene | |
| 2 | 春山 | shan | Natural | Visual | | Serene | NoSymbolism |
| 3 | 月 | yue | Natural | Visual | | Serene | Conventional |
| 3 | 山鸟 | niao | Natural | Visual | | Serene | NoSymbolism |
| 4 | 鸣 | niao | Natural | Auditory | | Serene | NoSymbolism |
| 4 | 春涧 | jian | Natural | Visual | | Serene | NoSymbolism |

Notes on difficult decisions (for example when the tone depends on context):

- BORDERLINE: 人 may be the experiencing subject rather than an independent image.
- 桂花 is classified as Visual because the line foregrounds falling flowers rather than fragrance.
- BORDERLINE: 鸣 is annotated as an auditory realization of niao although the noun is not explicitly repeated.
- The moon contributes to a serene atmosphere rather than necessarily expressing homesickness.
- The symbolism of 桂花 remains undecided.
- Movement and sound reinforce the overall stillness of the scene.

## Line-level features

| Line | Connection mode | Connecting device | Emotional turn? | Paradoxical logic | Parallelism? |
|------|-----------------|-------------------|-----------------|-------------------|--------------|
| 1 | Juxtaposed | | false | | |
| 2 | | | false | | |
| 3 | Connected | | false | | |
| 4 | Connected | | false | | |

## What happens in each translation

| Translation | Source image | Outcome | Target expression | Notes (modality, tone, symbolism) |
|-------------|--------------|---------|-------------------|-----------------------------------|
| niaomingjian_en | 人 (L1) | Retained | I | The general human figure becomes a first-person subject. |
| niaomingjian_en | 桂花 (L1) | Retained | osmanthus flowers | Visual imagery is retained. |
| niaomingjian_en | 春山 (L2) | Retained | hill | The seasonal modifier is expressed separately. |
| niaomingjian_en | 月 (L3) | Retained | moon | The serene contextual tone is retained. |
| niaomingjian_en | 山鸟 (L3) | Retained | birds | The mountain modifier is expressed separately. |
| niaomingjian_en | 鸣 (L4) | Retained | calling | Intermittent calling becomes continuous calling. |
| niaomingjian_en | 春涧 (L4) | Retained | spring ravine | BORDERLINE: Ravine foregrounds the landform rather than the watercourse. |

Line-level renderings (juxtaposition broken, added connective, turn lost, parallelism lost):

- L1: juxtaposition_broken = true.
- L1: added_connective = as.
- The temporal conjunction makes the relationship between the human state and the falling flowers explicit.
- No emotional turn is annotated in the source text.
- Parallelism loss is not assessed.

## Interpretive function

The poem illustrates how visual movement and auditory imagery can contribute to a unified atmosphere of stillness. Its contextual tone remains serene despite the transition from silence to birdsong.

S2 provides a framework for examining imagery, conventional symbolism, juxtaposition, and the construction of poetic atmosphere.

S3 supports the analysis of sensory modalities and contextual meaning, particularly the relationship between movement, sound, and emotional continuity.

The translation largely retains the source images but introduces changes in grammatical perspective, temporal frequency, and the explicitness of relationships between images.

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
- juxtapositionBroken
- addedConnective

The case raises questions about whether implicit subjects and auditory actions can be represented as realizations of the same image concept, and whether a change in temporal frequency should affect the rendering outcome.

## Annotation provenance

- Method (manual, LLM-drafted, human-verified): Manual
- Annotator: C
- Open questions:
  - Should 人 and I be annotated as independent image realizations?
  - Should 鸣 and calling be treated as realizations of niao?
  - Should 桂花 receive a conventional symbolism label?
  - Should hill be classified as Retained or Specified?
  - Should ravine be classified as Retained or Substituted?
  - Should the change from intermittent to continuous birdsong affect the rendering outcome?
  - Should symbolismLost be assessed for 月?
  - Does L1 qualify as Juxtaposed if 人 is excluded?
  - Should L4 remain Connected if 鸣 is excluded?
