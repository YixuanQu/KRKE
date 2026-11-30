# Competency Questions (draft v0.1)

Project: imagery in Tang poems and their English translations.
These questions define the scope of the ontology. If a label in `imagery-theory-synthesis.md` supports no question here, it should be dropped. If a question cannot be answered with the labels there, the scheme needs a new label.

Priority: **Core** = must be answerable in the first version; **Stretch** = answer if time allows.
Sources in brackets refer to S1 (Zhou et al. 2019), S2 (Yuan Xingpei), S3 (Sun Shaozhen), see the synthesis file.

## Group A. What happens to images in translation

| ID | Question | Needs | Priority |
|----|----------|-------|----------|
| A1 | Which source images are omitted in each translation, and how many per translator? | `ImageRendering.outcome` = Omitted | Core |
| A2 | Which images are substituted by a different English image, and by what? | outcome = Substituted, `targetRealization.surfaceForm` | Core |
| A3 | Which English images were added that have no counterpart in the Chinese text? | outcome = Added (S2: Pound adds meaning) | Core |
| A4 | For a given concept (e.g. 月), which English words do different translators use? | `Image` -> realizations in translations | Core |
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
| C3 | Do translators from different periods treat the same conventional symbol differently? | `Translation.year`, C1, C2 | Stretch |

## D. Structure: juxtaposition, thread, parallelism

| ID | Question | Needs | Priority |
|----|----------|-------|----------|
| D1 | In which lines are juxtaposed images joined by an English connective, and which connective? | `connectionMode`, `LineRendering.juxtapositionBroken` and `addedConnective` [S2] | Core |
| D2 | Which emotional turns in the Chinese poem are kept, weakened or lost in each translation? | `hasEmotionalTurn`, `LineRendering.turnLost` [S3] | Core |
| D3 | Which paradoxical-logic lines (无理而妙) are rationalized in translation? | `paradoxicalLogic` on the line, plus a line-level note of rationalization (no property yet) [S3] | Stretch |
| D4 | Is parallelism kept in translation, and does keeping it correlate with keeping the images? | `hasParallelism`, `LineRendering.parallelismLost` [S2] | Stretch |
| D5 | Does image density (images per line) differ between source and translation? | count of realizations per line | Stretch |

## E. Poets, poems and translators

| ID | Question | Needs | Priority |
|----|----------|-------|----------|
| E1 | Which images recur across a poet's poems (a poet's image group, S2), and are they rendered consistently by one translator? | `Image` linked to poet via poem; `ImageRendering` | Stretch |
| E2 | Which translation derives from another, and do derived translations share the same omissions? | `Translation.derivedFrom` [S2: Pound via Fenollosa] | Stretch |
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

Not yet decided: which translators and editions (check copyright and overlap; *Cathay* contains only 19 poems per S2), how many poems in total, and who annotates.

## Sketch queries

Assumed prefixes: `ex:` project vocabulary, `poem:` instances. Names are provisional and follow the synthesis file. The schema shown earlier in the conversation attached the outcome to the target realization; here it is attached to `ImageRendering`, because an omitted image has no target.

A1: omitted images per translator

```sparql
PREFIX ex: <https://example.org/imagery#>
SELECT ?translator (COUNT(?r) AS ?omitted)
WHERE {
  ?r a ex:ImageRendering ;
     ex:inTranslation ?t ;
     ex:outcome ex:Omitted .
  ?t ex:translator ?translator .
}
GROUP BY ?translator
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
4. Questions A5, B4, C3, D3, D4, E1 and E2 can be postponed without changing the core design.
