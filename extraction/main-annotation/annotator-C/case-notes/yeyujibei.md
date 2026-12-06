# Case: 夜雨寄北 — Note On a Rainy Night to a Friend in the North

## Case status

Decision:
- [ ] Keep
- [ ] Replace
- [ ] Modify

Why this poem is in the pilot set (which theory source analyzes it, and what it tests):

This poem tests repeated imagery, contextual tone, perceived and imagined imagery, emotional transitions, and the interaction between different temporal perspectives.

It also examines whether the translation preserves the emotional and temporal relationships between repeated image realizations.

The case draws on the theoretical frameworks of S2 and S3, particularly contextual meaning, repetition, emotional thread, and the poetic treatment of space and time.

---

## Poem

- Poet: Li Shangyin (李商隐)
- Source edition of the Chinese text: cn-poetry.com; printed edition not verified.
- Genre and meter: Seven-character quatrain (七言绝句).

| Line | Chinese text |
|------|--------------|
| 1 | 君问归期未有期 |
| 2 | 巴山夜雨涨秋池 |
| 3 | 何当共剪西窗烛 |
| 4 | 却话巴山夜雨时 |

## Translations used

| ID | Translator | Year | Edition | Public domain? |
|----|-----------|------|---------|----------------|
| yeyujibei_en | Possibly Witter Bynner (unverified) | Possibly 1929 | cn-poetry.com; possible match with The Jade Mountain | Unconfirmed |

Only quote translation text in full if it is in the public domain. Otherwise use short quotations and line references.

## Images (source text)

| Line | Surface form | Image concept | Referent category | Sensory modality | Presentation mode | Contextual tone | Symbolism |
|------|--------------|---------------|-------------------|------------------|-------------------|-----------------|-----------|
| 1 | 君 | ren | PersonFigure | | | Lonely | NoSymbolism |
| 2 | 巴山夜雨 | yu | Natural | Visual | | Lonely | NoSymbolism |
| 2 | 秋池 | chi | Natural | Visual | | Lonely | NoSymbolism |
| 3 | 西窗烛 | zhu_candle | Artifact | Visual | | Joyful | |
| 4 | 巴山夜雨 | yu | Natural | | | Nostalgic | NoSymbolism |

Notes on difficult decisions (for example when the tone depends on context):

- BORDERLINE: 君 refers to an absent addressee rather than a directly perceived human figure.
- PRESENCE: The addressee in L1 is provisionally classified as Remembered.
- 巴山夜雨 is treated as a single realization of the rain concept rather than being divided into mountain and rain.
- The rain in L2 is classified as Visual because its effect is represented through the rising water in the autumn pond.
- PRESENCE: The rain and pond in L2 belong to the directly perceived present scene.
- 西窗烛 is treated as a single candle image rather than being divided into window and candle.
- PRESENCE: The candle in L3 belongs to an imagined future reunion.
- The two occurrences of 巴山夜雨 share the same image ID but have separate realizations.
- The contextual tone changes from Lonely in L2 to Nostalgic in L4.
- PRESENCE: The rain in L4 is provisionally classified as Imagined because it is recalled within an imagined future situation.
- The sensory modality of the second rain realization is left blank because the image becomes the subject of conversation rather than direct perception.
- The symbolism of the candle remains undecided.

## Line-level features

| Line | Connection mode | Connecting device | Emotional turn? | Paradoxical logic | Parallelism? |
|------|-----------------|-------------------|-----------------|-------------------|--------------|
| 1 | | | false | | |
| 2 | Connected | | false | | |
| 3 | | | true | | |
| 4 | | | false | | |

## What happens in each translation

| Translation | Source image | Outcome | Target expression | Notes (modality, tone, symbolism) |
|-------------|--------------|---------|-------------------|-----------------------------------|
| yeyujibei_en | 君 (L1) | Retained | You | The reference to the absent addressee is retained. |
| yeyujibei_en | 巴山夜雨 (L2) | Retained | the rain | The geographical modifier is expressed separately. Presence changes from Perceived to Imagined. |
| yeyujibei_en | 秋池 (L2) | Retained | autumn pools | The singular pond becomes plural. Presence changes from Perceived to Imagined. |
| yeyujibei_en | 西窗烛 (L3) | Substituted | wicks | BORDERLINE: The candle is represented through one of its constituent parts. |
| yeyujibei_en | 巴山夜雨 (L4) | Retained | the rain | The geographical modifier is lost. The rain becomes part of an anticipated reunion rather than the subject of future recollection. |
| yeyujibei_en | No source realization | Added | your voice (L4) | BORDERLINE: An explicit auditory image is introduced through the addressee's voice. |

Line-level renderings (juxtaposition broken, added connective, turn lost, parallelism lost):

- L3: turn_lost = false.
- The anticipation of a future reunion is retained.
- BORDERLINE: The contrast between present perception and imagined reunion is weakened because the translation introduces dreaming in L2.
- Juxtaposition loss is not assessed because no source line is classified as Juxtaposed.
- Parallelism loss is not assessed.
- Symbolism loss and symbolism explanation remain unassessed.

## Interpretive function

The poem constructs an emotional relationship between present loneliness and the imagined happiness of a future reunion.

The repeated rain image is central to this relationship. In L2, the rain belongs to the present situation. In L4, the same rain becomes an experience that the poetic speaker imagines recalling in the future.

S2 (Yuan Xingpei) provides a framework for examining the combination of images and the contribution of repetition to the overall poetic atmosphere.

S3 (Sun Shaozhen) provides a framework for examining contextual meaning, emotional development, and the poetic transformation of temporal relationships.

The two occurrences of 巴山夜雨 illustrate how the same image concept can acquire different contextual meanings within a single poem.

The English translation retains the repeated rain image but modifies its temporal and experiential relationships.

In L2, the translation presents the rain and autumn pools through dreaming rather than direct present perception.

In L4, the translation presents the rain as part of an anticipated reunion, rather than explicitly preserving the original structure of recalling the present rainy night from an imagined future.

The emotional anticipation remains recognizable, but the original contrast between present experience and future recollection is weakened.

The theoretical frameworks of S2 and S3 are provisionally applied to this case. Direct analysis of this poem by either source has not been verified.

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
- sourceRealization
- targetRealization
- turnLost

The case demonstrates the importance of distinguishing an image concept from its individual realizations.

The two occurrences of 巴山夜雨 share the image ID yu but receive different contextual tones and presence annotations.

The case also raises questions about how nested temporal perspectives should be represented. The second occurrence of the rain is both imagined and associated with future recollection.

Presence is currently recorded in annotation notes rather than through a dedicated ontology property. Consequently, changes between perceived, remembered, and imagined imagery are not directly queryable as structured properties.

The translation also demonstrates that an image can be classified as Retained even when its temporal or experiential function changes.

The current annotation leaves connectingDevice and paradoxicalLogic unassessed, although repetition and temporal transformation are potentially relevant to this case.

## Annotation provenance

- Method (manual, LLM-drafted, human-verified): Manual
- Annotator: C
- Open questions:
  - Should 君 be treated as an independent image realization?
  - Should the presence of the absent addressee be classified as Remembered?
  - Should 巴山 be annotated separately as a geographical image?
  - Should the rain in L2 be classified as Visual or Auditory?
  - Should 西窗烛 be divided into window and candle?
  - Should the candle receive a conventional symbolism label?
  - Should wicks be classified as Substituted or Retained?
  - Should the second occurrence of 巴山夜雨 be classified as Imagined or Remembered?
  - Should the sensory modality of the second rain realization remain blank?
  - Is Nostalgic appropriate for the contextual tone of L4?
  - Should the repeated rain image be formally annotated through connectingDevice?
  - Should the temporal structure be annotated as SpaceTimeStretch under paradoxicalLogic?
  - Should presence be represented through a dedicated ontology property?
  - Should a separate mechanism record changes in temporal and experiential relationships between source and target images?
  - Should your voice be classified as Added or as an explicit rendering of the source act of speaking?
  - Does L4 constitute a second emotional turn?
  - Should turn_lost remain false when the original emotional contrast is weakened but not completely lost?
  - Can the translation attribution to Witter Bynner be confirmed against a printed edition?
