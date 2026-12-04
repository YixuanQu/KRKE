"""Compare pilot annotations of several annotators (standard library only).

Run from the repository root:

    python3 extraction/compare_pilot.py

Images are aligned by line and by overlapping surface form (江枫 / 枫 / 江+枫
count as the same image), not by image_id, so that different segmentations do
not look like disagreements about everything else. What could not be aligned
is reported separately. Kappa is Cohen's kappa; with a few dozen items it is
only a rough guide.
"""
import csv
import itertools
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent / "pilot"
SETS = {
    "A3": ROOT / "claude-v0.3",   # Claude draft re-annotated with codebook v0.3
    "A2": ROOT / "claude-v0.2",   # Claude draft, codebook v0.2 (reference)
    "B": ROOT / "annotator-B",    # codebook v0.2
    "C": ROOT / "annotator-C",    # codebook v0.2
}
POEMS = ("jingyesi", "shangshanzaoxing", "fengqiaoyebo", "xiariannantingxinda")


def rd(d, name):
    with open(d / f"{name}.csv", encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


class Annot:
    def __init__(self, d):
        self.real = {r["realization_id"]: r for r in rd(d, "realizations")
                     if r["realization_id"].startswith(POEMS)}
        self.img = {r["image_id"]: r for r in rd(d, "images")}
        self.rend = [r for r in rd(d, "renderings") if r["rendering_id"].split("_")[1] in POEMS
                     or r["source_realization_id"].startswith(POEMS)
                     or r["target_realization_id"].startswith(POEMS)]
        self.by_src = {r["source_realization_id"]: r for r in self.rend if r["source_realization_id"]}
        self.lines = {r["line_id"]: r for r in rd(d, "lines") if r["line_id"].startswith(POEMS)}
        self.lr = {r["source_line_id"]: r for r in rd(d, "line_renderings")
                   if r["source_line_id"].startswith(POEMS)}
        self.zh = [r for r in self.real.values() if r["lang"] == "zh"]
        self.added = [r for r in self.rend if not r["source_realization_id"]]

    def tgt(self, src_id):
        r = self.by_src.get(src_id)
        return self.real.get(r["target_realization_id"]) if r and r["target_realization_id"] else None


def align(a, b):
    """Pair zh realizations of two annotators on the same line with overlapping surface."""
    pairs, used = [], set()
    for x in sorted(a.zh, key=lambda r: r["realization_id"]):
        best = None
        for y in b.zh:
            if y["realization_id"] in used or x["line_id"] != y["line_id"]:
                continue
            sx, sy = x["surface_form"], y["surface_form"]
            common = len(set(sx) & set(sy))
            if not common:
                continue
            # prefer the same head word (label_zh), then containment, then more shared characters
            lx = a.img.get(x["image_id"], {}).get("label_zh", "")
            ly = b.img.get(y["image_id"], {}).get("label_zh", "")
            score = (lx == ly or lx in ly or ly in lx, sx in sy or sy in sx, common)
            if best is None or score > best[0]:
                best = (score, y)
        if best:
            pairs.append((x, best[1]))
            used.add(best[1]["realization_id"])
    matched_a = {x["realization_id"] for x, _ in pairs}
    return (pairs, [x for x in a.zh if x["realization_id"] not in matched_a],
            [y for y in b.zh if y["realization_id"] not in used])


def kappa(pairs):
    n = len(pairs)
    if not n:
        return float("nan")
    po = sum(x == y for x, y in pairs) / n
    ca, cb = Counter(x for x, _ in pairs), Counter(y for _, y in pairs)
    pe = sum(ca[k] * cb[k] for k in set(ca) | set(cb)) / (n * n)
    return 1.0 if pe == 1 else (po - pe) / (1 - pe)


def feats(A, x):
    """Per Chinese realization: the values that are compared."""
    rid = x["realization_id"]
    r = A.by_src.get(rid)
    t = A.tgt(rid)
    img = A.img.get(x["image_id"], {})
    return {
        "outcome": r["outcome"] if r else "",
        "sym_lost": r["symbolism_lost"] if r else "",
        "modality_zh": x["sensory_modality"],
        "tone_zh": x["contextual_tone"],
        "modality_en": t["sensory_modality"] if t else "",
        "tone_en": t["contextual_tone"] if t else "",
        "symbolism": img.get("symbolism", ""),
    }


def show(v):
    return v or "·"


def compare(name_a, name_b, A, B, verbose=True):
    pairs, only_a, only_b = align(A, B)
    print(f"\n### {name_a} vs {name_b}")
    print(f"images aligned {len(pairs)}; only {name_a}: {len(only_a)}; only {name_b}: {len(only_b)}")
    if verbose:
        print(f"  only {name_a}: " + ", ".join(f"{x['line_id'].split('_')[0][:4]}L{x['line_id'].split('_L')[1]}:{x['surface_form']}" for x in only_a))
        print(f"  only {name_b}: " + ", ".join(f"{y['line_id'].split('_')[0][:4]}L{y['line_id'].split('_L')[1]}:{y['surface_form']}" for y in only_b))
    rows = [(x, y, feats(A, x), feats(B, y)) for x, y in pairs]
    table = []
    for key in ("outcome", "modality_zh", "modality_en", "tone_zh", "tone_en", "symbolism", "sym_lost"):
        # compare only cells where both annotators wrote something, and also report the overlap of "filled"
        both = [(fa[key], fb[key]) for _, _, fa, fb in rows]
        filled = [(a, b) for a, b in both if a and b]
        agree_all = sum(a == b for a, b in both)
        agree_filled = sum(a == b for a, b in filled)
        table.append((key, len(both), agree_all, len(filled), agree_filled, kappa(filled)))
    print(f"{'label':13} {'n':>3} {'agree(all)':>11} {'both filled':>12} {'agree(filled)':>14} {'kappa':>6}")
    for key, n, aa, nf, af, k in table:
        print(f"{key:13} {n:>3} {aa:>6}/{n:<4} {nf:>12} {af:>9}/{nf:<4} {k:>6.2f}")
    if verbose:
        for key in ("outcome", "modality_zh", "modality_en"):
            diffs = [(x["realization_id"], fa[key], fb[key]) for x, y, fa, fb in rows if fa[key] != fb[key]]
            if diffs:
                print(f"  {key} disagreements:")
                for rid, va, vb in diffs:
                    short = rid.replace("shangshanzaoxing", "shang").replace("fengqiaoyebo", "feng").replace("xiariannantingxinda", "xia").replace("jingyesi", "jing")
                    print(f"    {short:28} {name_a}={show(va):12} {name_b}={show(vb)}")
    # added images, line level
    print(f"Added images: {name_a} {len(A.added)}, {name_b} {len(B.added)}")
    for key, col in (("connection_mode", "connection_mode"), ("emotional turn", "has_emotional_turn")):
        lines = sorted(set(A.lines) & set(B.lines))
        agree = sum(A.lines[l][col] == B.lines[l][col] for l in lines)
        print(f"{key:16} {agree}/{len(lines)} lines agree")
    turn_a = {l for l, r in A.lines.items() if r["has_emotional_turn"] == "true"}
    turn_b = {l for l, r in B.lines.items() if r["has_emotional_turn"] == "true"}
    if turn_a != turn_b:
        print(f"  turn lines: {name_a} {sorted(l.split('_zh_')[0][:5]+l.split('_zh')[1] for l in turn_a)} / {name_b} {sorted(l.split('_zh_')[0][:5]+l.split('_zh')[1] for l in turn_b)}")
    common = sorted(set(A.lr) & set(B.lr))
    jb = [(l, A.lr[l]["juxtaposition_broken"], B.lr[l]["juxtaposition_broken"]) for l in common]
    jb = [t for t in jb if t[1] or t[2]]
    print(f"juxtaposition_broken: {sum(a == b for _, a, b in jb)}/{len(jb)} agree (lines both annotated)")
    if verbose:
        for l, va, vb in jb:
            print(f"    {l.replace('_zh_', ' ')}: {name_a}={show(va)} {name_b}={show(vb)}")
    only_lr_a = sorted(set(A.lr) - set(B.lr)); only_lr_b = sorted(set(B.lr) - set(A.lr))
    if only_lr_a or only_lr_b:
        print(f"  line renderings only {name_a}: {[l.split('_zh_')[1] if '_zh_' in l else l for l in only_lr_a]}; only {name_b}: {[l.split('_zh_')[1] if '_zh_' in l else l for l in only_lr_b]}")
    return rows


def three_way(A, B, C):
    """Outcome agreement among three annotators on images that all three marked."""
    pa, _, _ = align(A, B)
    pc, _, _ = align(A, C)
    ma = {x["realization_id"]: y for x, y in pa}
    mc = {x["realization_id"]: y for x, y in pc}
    ids = [rid for rid in ma if rid in mc]
    unanimous, split = 0, []
    for rid in ids:
        x = A.real[rid]
        o = [feats(A, x)["outcome"], feats(B, ma[rid])["outcome"], feats(C, mc[rid])["outcome"]]
        if len(set(o)) == 1:
            unanimous += 1
        else:
            split.append((x["surface_form"], x["line_id"], o))
    print(f"\n### Three-way (A, B, C): images all three marked {len(ids)}; unanimous outcome {unanimous}")
    for s, lid, o in split:
        print(f"  {s:6} {lid.split('_')[0][:5]}L{lid.split('_L')[1]:3} A={o[0]:11} B={o[1]:11} C={o[2]}")


def main():
    ann = {k: Annot(v) for k, v in SETS.items()}
    print("# Pilot comparison (4 poems)")
    print("Images: " + ", ".join(f"{k} {len(a.zh)} zh realizations" for k, a in ann.items()))
    print("Note: B and C were annotated with codebook v0.2; A3 with v0.3. A2 is the same draft under v0.2.")
    for a, b in (("A3", "B"), ("A3", "C"), ("B", "C")):
        compare(a, b, ann[a], ann[b])
    print("\n## Reference: the v0.2 draft against B and C")
    for a, b in (("A2", "B"), ("A2", "C")):
        compare(a, b, ann[a], ann[b], verbose=False)
    three_way(ann["A3"], ann["B"], ann["C"])


if __name__ == "__main__":
    main()
