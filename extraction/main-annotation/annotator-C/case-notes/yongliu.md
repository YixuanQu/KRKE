# Case: 咏柳 — An Ode to the Willow

## Case status

Decision:
- [ ] Keep
- [ ] Replace
- [ ] Modify

Why this poem is in the pilot set (which theory source analyzes it, and what it tests):

This poem tests metaphorical imagery, explicit simile, the relationship between natural and artificial images, and the distinction between conventional symbolism and contextual tone.

It also examines image specification, substitution, and the introduction of an explicit human agent in English translation.

The case draws provisionally on the theoretical frameworks of S2 and S3.

---

## Poem

- Poet: He Zhizhang (贺知章)
- Source edition of the Chinese text: cn-poetry.com; printed edition not verified.
- Genre and meter: Seven-character quatrain (七言绝句).

| Line | Chinese text |
|------|--------------|
| 1 | 碧玉妆成一树高 |
| 2 | 万条垂下绿丝绦 |
| 3 | 不知细叶谁裁出 |
| 4 | 二月春风似剪刀 |

## Translations used

| ID | Translator | Year | Edition | Public domain? |
|----|-----------|------|---------|----------------|
| yongliu_en | Unknown | Unknown | cn-poetry.com, An Ode to the Willow; printed edition unverified | Unconfirmed |

Only quote translation text in full if it is in the public domain. Otherwise use short quotations and line references.

## Images (source text)

| Line | Surface form | Image concept | Referent category | Sensory modality | Presentation mode | Contextual tone | Symbolism |
|------|--------------|---------------|-------------------|------------------|-------------------|-----------------|-----------|
| 1 | 碧玉 | biyu | Natural | Visual | | Joyful | |
| 1 | 一树 | liu | Natural | Visual | | Joyful | ConventionalSymbol |
| 2 | 绿丝绦 | sitao | Artifact | Visual | | Joyful | NoSymbolism |
| 3 | 细叶 | ye | Natural | Visual | | Joyful | NoSymbolism |
| 4 | 春风 | feng_wind | Natural | Tactile | | Joyful | |
| 4 | 剪刀 | jiandao | Artifact | Visual | | Joyful | NoSymbolism |

Notes on difficult decisions (for example when the tone depends on context):

- BORDERLINE: 碧玉 functions as a metaphorical image rather than a directly present object.
- 一树 is annotated using the image concept liu because the poem explicitly concerns a willow tree.
- SYMBOL: The willow has a conventional association with parting.
- The conventional association with parting is not clearly activated in this poem.
- BORDERLINE: 绿丝绦 metaphorically represents the hanging willow branches.
- 万条 is not separately annotated as a branch image in order to avoid possible duplication.
- 细叶 is treated as an independent natural image.
- 春风 is provisionally classified as Tactile, although its effects rather than direct bodily perception are foregrounded.
- BORDERLINE: 剪刀 functions as the vehicle of an explicit simile.
- The contextual tone is consistently classified as Joyful because the poem expresses admiration for the vitality and beauty of spring.
- Presentation mode remains unassessed.

## Line-level features

| Line | Connection mode | Connecting device | Emotional turn? | Paradoxical logic | Parallelism? |
|------|-----------------|-------------------|-----------------|-------------------|--------------|
| 1 | Connected | | false | | |
| 2 | | | false | | |
| 3 | | | false | | |
| 4 | Connected | | false | | |

## What happens in each translation

| Translation | Source image | Outcome | Target expression | Notes (modality, tone, symbolism) |
|-------------|--------------|---------|-------------------|-----------------------------------|
| yongliu_en | 碧玉 (L1) | Retained | green of jades | The jade image and its colour are retained. |
| yongliu_en | 一树 (L1) | Specified | willow | The tree species is explicitly identified. |
| yongliu_en | 绿丝绦 (L2) | Substituted | silken braids | The metaphorical object changes from ribbons to braids. |
| yongliu_en | 细叶 (L3) | Retained | leaves so fine | The leaf image is retained. |
| yongliu_en | No source realization | Added | tailor (L3) | BORDERLINE: The implicit agent of cutting is made explicit. |
| yongliu_en | 春风 (L4) | Retained | vernal winds | The seasonal wind image is retained. |
| yongliu_en | 剪刀 (L4) | Substituted | scissors’ blades | BORDERLINE: The scissors are represented through their blades. |

Line-level renderings (juxtaposition broken, added connective, turn lost, parallelism lost):

- No line-level rendering records are required under the current Core annotation rules.
- No source line is classified as Juxtaposed.
- No emotional turn is annotated in the source text.
- The rhetorical question in L3 and its answer in L4 are treated as a rhetorical development rather than an emotional transition.
- Parallelism loss is not assessed.

## Interpretive function

The poem constructs an image of spring through a series of comparisons between natural scenery and material objects.

The willow is associated with jade, its branches with silk ribbons, and the spring wind with scissors. These comparisons transform natural growth into an artistic process of decoration and creation.

The rhetorical question concerning the fine leaves is answered through the personification and metaphorical representation of the spring wind.

The case illustrates the distinction between conventional symbolism and contextual meaning. Although the willow is conventionally associated with parting, its function in this poem is primarily connected with the beauty and vitality of spring.

S2 provides a possible framework for examining the relationship between objective images, conventional symbolism, and subjective feeling.

S3 provides a possible framework for examining contextual meaning, metaphorical relationships, and the emotional continuity of the poem.

The English translation retains the general spring imagery but changes several metaphorical objects and introduces an explicit tailor figure.

For the rendering of 一树 in L1, symbolism_lost is provisionally marked true and symbolism_explained is marked false because the conventional association with parting is not evoked in the aligned English line.

However, this association is not clearly activated in the Chinese poem either. The current annotation may therefore overestimate the loss of symbolism in translation.

The theoretical frameworks of S2 and S3 are provisionally applied to this case. Direct analysis of this poem by either source has not been verified.

## Function in the ontology

This case exercises the following classes:

- Image
- ImageRealization
- Translation
- Line
- ImageRendering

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
- sourceRealization
- targetRealization

The case raises questions about whether metaphorical objects should be annotated as independent image concepts even when they are not physically present in the represented scene.

It also tests whether an image can retain its conventional symbolic classification without activating that symbolic meaning in a particular poem.

A further issue concerns the distinction between genuinely added images and the explicit realization of an agent that is implicit in the source text.

The case illustrates a possible limitation of the current symbolism assessment mechanism. The absence of a conventional association in the target line does not necessarily constitute a translation loss when the association is also inactive in the source context.

The poem also provides a potential case for examining metaphorical relationships through presentationMode and connectingDevice, which remain unassessed under the current Core annotation scope.

## Annotation provenance

- Method (manual, LLM-drafted, human-verified): Manual
- Annotator: C
- Open questions:
  - Should 碧玉 be treated as an independent metaphorical image?
  - Should 碧玉 receive a conventional symbolism label?
  - Should 一树 use the image ID liu or shu?
  - Should 万条 be separately annotated as a willow branch image?
  - Should 绿丝绦 be treated as an independent image or only as a metaphorical description of branches?
  - Should 春风 be classified as Tactile when direct tactile perception is not explicitly expressed?
  - Should 剪刀 be treated as an independent metaphorical image?
  - Should metaphorical presentation be formally annotated through presentationMode?
  - Should the rendering of 一树 as willow be classified as Specified or Retained?
  - Should silken braids be classified as Substituted?
  - Should tailor be classified as Added or as the explication of an implicit agent?
  - Should scissors’ blades be classified as Substituted or Retained?
  - Should symbolismLost be assessed when the conventional symbolic meaning is not activated in the source context?
  - Should the ontology distinguish conventional symbolism from contextually activated symbolism?
  - Should the explicit simile in L4 be represented through connectingDevice?
  - Should the rhetorical question and answer be represented as a separate line-level feature?
  - Can the translator and translation edition be identified?
