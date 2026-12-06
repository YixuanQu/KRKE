# Case: 江雪 — River-snow

## Case status

Decision:
- [ ] Keep
- [ ] Replace
- [ ] Modify

Why this poem is in the pilot set (which theory source analyzes it, and what it tests):

This poem tests image juxtaposition, absent imagery, contextual tone, and the relationship between natural scenery and human figures. It also examines cross-line alignment, changes in modifiers, and the explicit expression of relationships between images in English translation. These aspects relate to the theoretical frameworks of S2 and S3.

---

## Poem

- Poet: Liu Zongyuan (柳宗元)
- Source edition of the Chinese text: cn-poetry.com; printed edition not verified.
- Genre and meter: Five-character quatrain (五言绝句).

| Line | Chinese text |
|------|--------------|
| 1 | 千山鸟飞绝 |
| 2 | 万径人踪灭 |
| 3 | 孤舟蓑笠翁 |
| 4 | 独钓寒江雪 |

## Translations used

| ID | Translator | Year | Edition | Public domain? |
|----|-----------|------|---------|----------------|
| jiangxue_en | Possibly Witter Bynner (unverified) | Possibly 1929 | cn-poetry.com, River-snow; possible match with The Jade Mountain | Unconfirmed |

Only short quotations and line references are used because the translation attribution and copyright status have not been confirmed.

## Images (source text)

| Line | Surface form | Image concept | Referent category | Sensory modality | Presentation mode | Contextual tone | Symbolism |
|------|--------------|---------------|-------------------|------------------|-------------------|-----------------|-----------|
| 1 | 千山 | shan | Natural | Visual | | Desolate | NoSymbolism |
| 1 | 鸟 | niao | Natural | | | Desolate | NoSymbolism |
| 2 | 万径 | jing | Social | Visual | | Desolate | NoSymbolism |
| 2 | 人踪 | renzong | Social | | | Desolate | NoSymbolism |
| 3 | 孤舟 | zhou | Artifact | Visual | | Lonely | |
| 3 | 蓑笠翁 | yuweng | PersonFigure | Visual | | Lonely | |
| 4 | 寒江 | jiang | Natural | Visual | | Desolate | |
| 4 | 雪 | xue | Natural | Visual | | Desolate | |

Notes on difficult decisions (for example when the tone depends on context):

- BORDERLINE: 鸟 and 人踪 are explicitly absent but contribute to the construction of the deserted landscape.
- The sensory modalities of absent images are left blank.
- 人踪 is treated as a single image concept rather than being divided into a person and traces.
- 蓑笠翁 is treated as a composite human figure rather than being divided into clothing and person.
- 孤舟 is provisionally distinguished from the existing concept yuzhou.
- 寒江 is classified as Visual, although coldness also suggests tactile perception.
- Desolate describes the surrounding landscape, while Lonely describes the isolated boat and fisherman.
- The symbolism of 舟, 渔翁, 江, and 雪 remains undecided.

## Line-level features

| Line | Connection mode | Connecting device | Emotional turn? | Paradoxical logic | Parallelism? |
|------|-----------------|-------------------|-----------------|-------------------|--------------|
| 1 | Juxtaposed | | false | | |
| 2 | Juxtaposed | | false | | |
| 3 | Juxtaposed | | false | | |
| 4 | Juxtaposed | | false | | |

## What happens in each translation

| Translation | Source image | Outcome | Target expression | Notes (modality, tone, symbolism) |
|-------------|--------------|---------|-------------------|-----------------------------------|
| jiangxue_en | 千山 (L1) | Retained | A hundred mountains | The numerical modifier changes. |
| jiangxue_en | 鸟 (L1) | Retained | no bird | The absence of birds is retained. |
| jiangxue_en | 万径 (L2) | Retained | A thousand paths | The numerical modifier changes. |
| jiangxue_en | 人踪 (L2) | Specified | footprint | General human traces are specified as footprints. |
| jiangxue_en | 孤舟 (L3) | Explicated | A little boat | A size modifier is introduced while the original modifier 孤 is lost. |
| jiangxue_en | 蓑笠翁 (L3) | Retained | An old man fishing (L4) | The human figure shifts to L4. The clothing is expressed separately in L3 and the hat is omitted. |
| jiangxue_en | 寒江 (L4) | Retained | cold river | The natural image and coldness are retained. |
| jiangxue_en | 雪 (L4) | Retained | snow | The snow image is retained. |

Line-level renderings (juxtaposition broken, added connective, turn lost, parallelism lost):

- L1: juxtaposition_broken = false. The conjunction and coordinates the images without specifying their relationship.
- L2: juxtaposition_broken = true; added_connective = without.
- L3: juxtaposition_broken is left blank because the human figure shifts to L4.
- L4: juxtaposition_broken = true; added_connective = in.
- BORDERLINE: The L4 decision involves a relocated human figure rather than only the original images in that line.
- No emotional turn is annotated in the source text.
- Parallelism loss is not assessed.
- Symbolism loss and symbolism explanation remain unassessed.

## Interpretive function

The poem constructs a deserted winter landscape through natural imagery, absent living beings, and an isolated human figure.

The absence of birds and human traces contributes to the atmosphere rather than merely indicating missing objects. The contrast between the extensive landscape and the solitary fisherman reinforces the sense of isolation.

S2 provides a framework for examining image juxtaposition, the combination of natural and human images, and the construction of poetic atmosphere.

S3 provides a framework for examining contextual tone and emotional continuity across the image cluster.

The translation largely retains the source images but modifies numerical expressions, replaces descriptive modifiers, introduces explicit grammatical connections, and relocates the human figure across lines.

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
- outcome
- juxtapositionBroken
- addedConnective
- sourceRealization
- targetRealization

The case raises questions about how absent images should be represented and whether sensory modalities can be assigned to entities that are explicitly absent.

It also tests cross-line alignment between source and target realizations, the treatment of composite images, and the distinction between changes in image concepts and changes in descriptive modifiers.

The case further exposes uncertainty in assessing juxtaposition when images are omitted, separated, or relocated across translation lines.

## Annotation provenance

- Method (manual, LLM-drafted, human-verified): Manual
- Annotator: C
- Open questions:
  - Should explicitly absent birds and human traces be annotated as image realizations?
  - Should absent images receive a sensory modality?
  - Should absence be represented through a dedicated presence category?
  - Should 径 be classified as Social or another referent category?
  - Should 人踪 be treated as an independent image concept?
  - Should zhou and yuzhou be merged?
  - Should 蓑笠翁 be divided into clothing and human figure?
  - Should the separately expressed cloak receive an independent target realization?
  - Should 寒江 be classified as Visual or Tactile?
  - Should 孤舟 and 蓑笠翁 receive Lonely or Desolate as their contextual tone?
  - Should conventional symbolism be assigned to the boat, fisherman, river, and snow?
  - Should the translation of 人踪 as footprint be classified as Specified?
  - Should the translation of 孤舟 as little boat be classified as Explicated or Retained?
  - Should all four source lines be classified as Juxtaposed?
  - Does and preserve the original juxtaposition in L1?
  - Does without break the original juxtaposition in L2?
  - How should juxtapositionBroken be assessed when an image shifts to another line?
  - Does the transition from the deserted landscape to the solitary fisherman constitute an emotional turn?
  - Should the parallelism between L1 and L2 be formally annotated?
  - Can the translation attribution to Witter Bynner be confirmed?
