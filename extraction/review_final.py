"""Structural review of extraction/final/*.csv (beyond data/check_data.py).

Usage (repository root):  python3 extraction/review_final.py
Prints findings; exit status 0 always (these are things to look at, not hard errors).
"""
import csv
import re
from collections import Counter, defaultdict
from pathlib import Path

FINAL = Path(__file__).resolve().parent / "final"
POEMS = ["denggao", "chunwang", "yueyeyishedi", "xiangsi",
         "shanjuqiuming", "niaomingjian", "zhulikuan", "chunxiao", "jiangxue", "huanghelousong",
         "chan", "yeyujibei", "yongliu", "guohuaqinggong", "qiuxi", "zaofabaidicheng"]
TONES = {"Lonely", "Nostalgic", "Desolate", "Serene", "Lofty", "Joyful", "Anxious", "Grieving", "Puzzled"}


def rd(n):
    with open(FINAL / f"{n}.csv", encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def main():
    img = {r["image_id"]: r for r in rd("images")}
    real = {r["realization_id"]: r for r in rd("realizations")}
    rend = rd("renderings")
    lines = {r["line_id"]: r for r in rd("lines")}
    lr = rd("line_renderings")
    out = []

    def f(kind, msg):
        out.append((kind, msg))

    # 1. counts
    zh = [r for r in real.values() if r["lang"] == "zh"]
    en = [r for r in real.values() if r["lang"] == "en"]
    added = [r for r in rend if not r["source_realization_id"]]
    per = Counter(r["realization_id"].split("_")[0] for r in zh)
    f("COUNT", f"{len(zh)} Chinese realizations, {len(en)} English realizations, {len(added)} Added, {len(img)} images, {len(rend)} renderings, {len(lr)} line renderings")
    f("COUNT", "Chinese realizations per poem: " + ", ".join(f"{p} {per[p]}" for p in POEMS))
    g1 = sum(per[p] for p in POEMS[:4])
    f("COUNT", f"group 1: {g1} Chinese realizations (the record says 40), Added {sum(1 for r in added if r['rendering_id'].split('_')[0] in POEMS[:4])} (the record says 2)")

    # 2. one rendering per zh realization; outcome vs target
    by_src = defaultdict(list)
    for r in rend:
        if r["source_realization_id"]:
            by_src[r["source_realization_id"]].append(r)
    for r in zh:
        if len(by_src[r["realization_id"]]) != 1:
            f("PROBLEM", f"{r['realization_id']}: {len(by_src[r['realization_id']])} renderings")
    for r in rend:
        o, s, t = r["outcome"], r["source_realization_id"], r["target_realization_id"]
        if o == "Omitted" and t:
            f("PROBLEM", f"{r['rendering_id']}: Omitted but has a target")
        if o == "Added" and (s or not t):
            f("PROBLEM", f"{r['rendering_id']}: Added needs a target and no source")
        if o not in ("Omitted", "Added") and not t:
            f("PROBLEM", f"{r['rendering_id']}: {o} without a target")

    # 3. images: one label per id, one id per label, attributes
    by_label = defaultdict(set)
    for i in img.values():
        by_label[i["label_zh"]].add(i["image_id"])
    for l, ids in by_label.items():
        if len(ids) > 1:
            f("NOTE", f"label {l} has several ids: {sorted(ids)}")
    used = {r["image_id"] for r in real.values()}
    for i in img:
        if i not in used:
            f("PROBLEM", f"image {i} is not used by any realization")
    for i in img.values():
        if i["conventional_connotation"] and i["symbolism"] != "ConventionalSymbol":
            f("PROBLEM", f"image {i['image_id']}: connotation {i['conventional_connotation']} without ConventionalSymbol")
        if i["conventional_connotation"] and i["conventional_connotation"] not in TONES:
            f("PROBLEM", f"image {i['image_id']}: connotation {i['conventional_connotation']} not in the tone list")
        if not i["symbolism"]:
            f("OPEN", f"image {i['image_id']} ({i['label_zh']}): symbolism not judged")
        if not i["wikidata_or_wordnet"]:
            pass
    nowd = [i["label_zh"] for i in img.values() if not i["wikidata_or_wordnet"]]
    f("OPEN", f"{len(nowd)} of {len(img)} images have no Wikidata/WordNet link")

    # 4. symbolism flags: only for symbolic images; symbolic images with a target should have both flags
    for r in rend:
        src = real.get(r["source_realization_id"]) or real.get(r["target_realization_id"])
        im = img[src["image_id"]]
        sym = im["symbolism"] in ("ConventionalSymbol", "PersonalSymbol")
        flags = r["symbolism_lost"] != "" or r["symbolism_explained"] != ""
        if flags and not sym:
            f("PROBLEM", f"{r['rendering_id']}: symbolism flags on a {im['symbolism'] or 'not judged'} image")
        if sym and not flags and r["outcome"] != "Added":
            f("OPEN", f"{r['rendering_id']} ({im['label_zh']}, {r['outcome']}): symbolic image without symbolism_lost / explained")
        if r["symbolism_lost"] == "true" and r["symbolism_explained"] == "true":
            f("PROBLEM", f"{r['rendering_id']}: lost and explained both true")

    # 5. lines
    zh_by_line = Counter(r["line_id"] for r in zh)
    lr_by_src = {r["source_line_id"]: r for r in lr}
    for lid, l in lines.items():
        if l["poem_id"] not in POEMS:
            continue
        n = zh_by_line[lid]
        if l["connection_mode"] and n < 2:
            f("PROBLEM", f"{lid}: connection_mode {l['connection_mode']} with {n} image(s)")
        if not l["connection_mode"] and n >= 2:
            f("OPEN", f"{lid}: {n} images but connection_mode is empty")
        needs = l["connection_mode"] == "Juxtaposed" or l["has_emotional_turn"] == "true"
        if needs and lid not in lr_by_src:
            f("PROBLEM", f"{lid}: Juxtaposed/turn line without a line_renderings row")
        if not needs and lid in lr_by_src:
            f("PROBLEM", f"{lid}: line_renderings row on a line that is neither Juxtaposed nor a turn")
        if l["has_emotional_turn"] == "true" and not l["turn_description"]:
            f("PROBLEM", f"{lid}: turn without turn_description")
    for poem in POEMS:
        t = [l for lid, l in lines.items() if l["poem_id"] == poem and l["has_emotional_turn"] == "true"]
        if len(t) != 1:
            f("OPEN", f"{poem}: {len(t)} lines marked as an emotional turn")
    for r in lr:
        l = lines[r["source_line_id"]]
        if l["connection_mode"] == "Juxtaposed" and r["juxtaposition_broken"] == "":
            f("OPEN", f"{r['line_rendering_id']}: Juxtaposed line, juxtaposition_broken empty")
        if r["juxtaposition_broken"] == "true" and not r["added_connective"]:
            f("PROBLEM", f"{r['line_rendering_id']}: juxtaposition_broken true without added_connective")
        if l["has_emotional_turn"] == "true" and r["turn_lost"] == "":
            f("OPEN", f"{r['line_rendering_id']}: turn line, turn_lost empty")

    # 6. provenance
    methods = Counter((r["annotation_method"], r["annotator"]) for r in list(real.values()) + rend + lr)
    f("COUNT", f"annotation_method / annotator: {dict(methods)}")

    # 7. notes: PRESENCE tag first
    for r in real.values():
        if "PRESENCE" in r["note"] and not re.match(r"PRESENCE\??: (Remembered|Imagined)", r["note"]):
            f("PROBLEM", f"{r['realization_id']}: PRESENCE tag not at the start of the note: {r['note'][:40]}")
        if re.match(r"PRESENCE: Perceived", r["note"]):
            f("PROBLEM", f"{r['realization_id']}: PRESENCE: Perceived is the default and is not written")

    order = {"PROBLEM": 0, "OPEN": 1, "NOTE": 2, "COUNT": 3}
    for kind, msg in sorted(out, key=lambda t: order[t[0]]):
        print(f"{kind:8} {msg}")


if __name__ == "__main__":
    main()
