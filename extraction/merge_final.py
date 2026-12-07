"""Merge the A, B and C main annotations into one final version, following the adjudication record
("KRKE 第一组裁定记录", groups 1-3).

Run from the repository root:   python3 extraction/merge_final.py
Writes extraction/final/*.csv (the three annotators' own files are not touched), then run
   python3 data/check_data.py extraction/final

How it works
- Each group has a base annotator (the one whose rows are closest to the adjudicated result).
- Rows are aligned across annotators by line and overlapping surface/label (image ids differ).
- `PATCHES` (extraction/merge_patches.py) holds one entry per adjudication decision.
- Image ids are regenerated from labels (same concept, same id; homophones get a suffix).
"""
import copy
import csv
import re
import sys
from collections import OrderedDict, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DIRS = {"A": ROOT / "pilot/annotator-A", "B": ROOT / "annotation/annotator-B", "C": ROOT / "main-annotation/annotator-C"}
OUT = ROOT / "final"
GROUPS = OrderedDict([
    (1, dict(poems=["denggao", "chunwang", "yueyeyishedi", "xiangsi"], base="B", others=["A"])),
    (2, dict(poems=["shanjuqiuming", "niaomingjian", "zhulikuan", "chunxiao", "jiangxue", "huanghelousong"], base="C", others=["B"])),
    (3, dict(poems=["chan", "yeyujibei", "yongliu", "guohuaqinggong", "qiuxi", "zaofabaidicheng"], base="C", others=["A"])),
])
POEM_GROUP = {p: g for g, v in GROUPS.items() for p in v["poems"]}
GROUP_OF = POEM_GROUP


def rd(k, name):
    with open(DIRS[k] / f"{name}.csv", encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def pres(note):
    m = re.match(r"\s*PRESENCE\??:\s*(Perceived|Remembered|Imagined)", note or "")
    return m.group(1) if m else "Perceived"


def set_pres(note, value):
    """Write `PRESENCE: value` at the start of the note (nothing for Perceived)."""
    note = re.sub(r"^\s*PRESENCE\??:\s*(Perceived|Remembered|Imagined)[^.]*\.?\s*", "", note or "")
    return note if value in (None, "", "Perceived") else f"PRESENCE: {value}. {note}".strip()


class Entry:
    """One Chinese image in one poem, with its English counterpart and rendering (or an Added image: zh is None)."""

    def __init__(self, k, poem, line, zh, en, rend, img):
        self.k, self.poem, self.line = k, poem, line
        self.zh, self.en, self.rend, self.img = zh, en, rend, img
        self.alt = {}  # annotator -> aligned Entry

    @property
    def surface(self):
        return (self.zh or self.en)["surface_form"]

    @property
    def label(self):
        return self.img["label_zh"]

    def __repr__(self):
        return f"<{self.k} {self.poem} L{self.line} {self.surface}/{self.label}>"


class Ann:
    def __init__(self, k):
        self.k = k
        self.img = {r["image_id"]: r for r in rd(k, "images")}
        real = {r["realization_id"]: r for r in rd(k, "realizations")}
        self.real = real
        self.entries = []
        used_t = set()
        by_src = {}
        for r in rd(k, "renderings"):
            by_src[r["source_realization_id"]] = r
        for rid, r in real.items():
            if r["lang"] != "zh":
                continue
            poem = rid.split("_")[0]
            if poem not in POEM_GROUP:
                continue
            rend = by_src.get(rid)
            en = real.get(rend["target_realization_id"]) if rend and rend["target_realization_id"] else None
            if en:
                used_t.add(en["realization_id"])
            self.entries.append(Entry(k, poem, int(r["line_id"].split("_L")[1]), r, en, rend, self.img[r["image_id"]]))
        for r in rd(k, "renderings"):
            if not r["source_realization_id"]:
                en = real[r["target_realization_id"]]
                poem = en["realization_id"].split("_")[0]
                if poem in POEM_GROUP:
                    self.entries.append(Entry(k, poem, int(en["line_id"].split("_L")[1]), None, en, r, self.img[en["image_id"]]))
        self.lines = {r["line_id"]: r for r in rd(k, "lines")}
        self.lr = {r["source_line_id"]: r for r in rd(k, "line_renderings")}

    def at(self, poem, line):
        return [e for e in self.entries if e.poem == poem and e.line == line]


def align(xs, ys):
    """Greedy alignment of two entry lists on the same poem and line (zh entries only)."""
    cand = []
    for x in xs:
        for y in ys:
            if x.poem != y.poem or x.line != y.line or not x.zh or not y.zh:
                continue
            sx, sy, lx, ly = x.surface, y.surface, x.label, y.label
            common = len(set(sx + lx) & set(sy + ly))
            if not common:
                continue
            cand.append(((lx == ly or lx in ly or ly in lx, sx in sy or sy in sx, common), id(x), id(y), x, y))
    cand.sort(key=lambda t: t[0], reverse=True)
    ux, uy, out = set(), set(), []
    for sc, ix, iy, x, y in cand:
        if ix in ux or iy in uy:
            continue
        ux.add(ix), uy.add(iy), out.append((x, y))
    return out


def load():
    return {k: Ann(k) for k in "ABC"}


# ---------------------------------------------------------------------------------------------
# Assemble a group: base entries + aligned alternatives, then apply patches
# ---------------------------------------------------------------------------------------------
def assemble(anns, g):
    cfg = GROUPS[g]
    base = anns[cfg["base"]]
    entries = [copy.deepcopy_entry(e) if False else clone(e) for e in base.entries if e.poem in cfg["poems"]]
    for o in cfg["others"]:
        pairs = align([e for e in entries], [e for e in anns[o].entries if e.poem in cfg["poems"]])
        for x, y in pairs:
            x.alt[o] = y
    return entries


def clone(e):
    n = Entry(e.k, e.poem, e.line, copy.deepcopy(e.zh), copy.deepcopy(e.en), copy.deepcopy(e.rend), copy.deepcopy(e.img))
    n.idov = None
    return n


def find(entries, poem, line, key):
    if key.startswith("en:"):
        k = key[3:]
        hit = [e for e in entries if e.poem == poem and e.line == line and not e.zh and k in e.en["surface_form"]]
    else:
        hit = [e for e in entries if e.poem == poem and e.line == line and e.zh]
        exact = [e for e in hit if key in (e.label, e.surface)]
        hit = exact or [e for e in hit if key in e.surface or key in e.label]
    if len(hit) != 1:
        raise KeyError(f"patch target {poem} L{line} {key!r}: {len(hit)} matches {hit}")
    return hit[0]


def set_bl(note, flag, reason=""):
    """Add or remove the BORDERLINE flag; a leading PRESENCE: tag stays first."""
    note = note or ""
    has = "BORDERLINE" in note
    m = re.match(r"(\s*PRESENCE\??:\s*(?:Perceived|Remembered|Imagined)[^.]*\.\s*)(.*)", note, re.S)
    head, rest = (m.group(1), m.group(2)) if m else ("", note)
    if flag and not has:
        rest = (f"BORDERLINE: {reason}".strip().rstrip(":") + (". " + rest if rest else ""))
    elif not flag and has:
        rest = re.sub(r"BORDERLINE:?[^.;]*[.;]?\s*", "", rest).strip()
    return (head.rstrip() + " " if head else "") + rest


def apply_ops(e, ops, anns):
    for k, v in ops.items():
        if k == "drop":
            e.dropped = True
            continue
        if k == "id":
            e.idov = v
            continue
        if k == "pres_zh":
            e.zh["note"] = set_pres(e.zh["note"], v)
            continue
        if k == "pres_en":
            e.en["note"] = set_pres(e.en["note"], v)
            continue
        if k in ("bl_zh", "bl_en"):
            tgt = e.zh if k == "bl_zh" else e.en
            flag, reason = (v if isinstance(v, tuple) else (v, ""))
            tgt["note"] = set_bl(tgt["note"], flag, reason)
            continue
        if k in ("zh", "en", "rend", "img"):  # replace the whole row by the aligned annotator's row
            alt = e.alt.get(v[1])
            if alt is None:
                raise KeyError(f"no aligned {v[1]} entry for {e}")
            setattr(e, k, copy.deepcopy(getattr(alt, k)))
            continue
        if k.endswith("+"):  # append text to a column
            part, col = k[:-1].split(".", 1)
            tgt = {"zh": e.zh, "en": e.en, "rend": e.rend, "img": e.img}[part]
            if v.startswith("SYMBOL:") and "SYMBOL:" in tgt[col]:
                continue  # the annotator already recorded the association
            tgt[col] = (tgt[col] + "; " if tgt[col] else "") + v
            continue
        part, col = k.split(".", 1)
        tgt = {"zh": e.zh, "en": e.en, "rend": e.rend, "img": e.img}[part]
        if isinstance(v, str) and re.fullmatch(r"@[ABC]", v):
            alt = e.alt.get(v[1])
            if alt is None:
                raise KeyError(f"no aligned {v[1]} entry for {e}")
            src = {"zh": alt.zh, "en": alt.en, "rend": alt.rend, "img": alt.img}[part]
            if src is None:
                tgt[col] = ""
            else:
                tgt[col] = src[col]
        else:
            if tgt is None:
                raise KeyError(f"{e} has no {part}")
            tgt[col] = v


# ---------------------------------------------------------------------------------------------
# Lines and line renderings
# ---------------------------------------------------------------------------------------------
def assemble_lines(anns, g):
    cfg = GROUPS[g]
    base = anns[cfg["base"]]
    lines = {lid: dict(r) for lid, r in base.lines.items() if r["poem_id"] in cfg["poems"]}
    lrs = {src: dict(r) for src, r in base.lr.items() if src.split("_")[0] in cfg["poems"]}
    return lines, lrs


def apply_line_patch(lines, lrs, anns, p):
    lid = f"{p['poem']}_zh_L{p['line']}"
    if "line" in p["ops"]:
        for col, v in p["ops"]["line"].items():
            if isinstance(v, str) and re.fullmatch(r"@[ABC](\|.*)?", v):
                v = anns[v[1]].lines[lid][col] + (v.split("|", 1)[1] if "|" in v else "")
            lines[lid][col] = v
    lro = p["ops"].get("lr")
    if lro == "drop":
        lrs.pop(lid, None)
    elif isinstance(lro, str) and re.fullmatch(r"@[ABC]", lro):
        lrs[lid] = dict(anns[lro[1]].lr[lid])
    elif isinstance(lro, dict):
        row = lrs.get(lid) or {"line_rendering_id": "", "translation_id": f"{p['poem']}_en", "source_line_id": lid,
                               "target_line_id": f"{p['poem']}_en_L{p['line']}", "juxtaposition_broken": "", "added_connective": "",
                               "turn_lost": "", "parallelism_lost": "", "annotation_method": "", "annotator": "", "note": ""}
        row.update(lro)
        lrs[lid] = row


# ---------------------------------------------------------------------------------------------
# Emission
# ---------------------------------------------------------------------------------------------
ANNOTATOR = "A+B+C"
METHOD = "HumanVerified"
ID_OVERRIDE = {"书": "shu_letter", "树": "shu_tree", "渚": "zhu_islet", "竹": "zhu_bamboo", "风": "feng_wind"}


def id_registry(anns):
    reg = {}
    for k in "ACB":  # later annotators win, B/C ids are the codebook-style ones
        for r in anns[k].img.values():
            reg[r["label_zh"]] = r["image_id"]
    reg.update(ID_OVERRIDE)
    return reg


def write(name, rows, cols):
    OUT.mkdir(exist_ok=True)
    with open(OUT / f"{name}.csv", "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols, lineterminator="\n")
        w.writeheader()
        for r in rows:
            w.writerow({c: r.get(c, "") for c in cols})


def emit(final_entries, final_lines, final_lrs, anns, wikidata):
    reg = id_registry(anns)
    cols = {n: [l for l in __import__("csv").reader(open(ROOT.parent / "data" / f"{n}.csv", encoding="utf-8")).__next__()] for n in
            ("images", "realizations", "renderings", "lines", "line_renderings", "poems", "translations", "translation_lines")}
    images, reals, rends, notes = OrderedDict(), [], [], []
    used = defaultdict(int)
    for e in sorted(final_entries, key=lambda e: (list(POEM_GROUP).index(e.poem), e.line, e.zh is None)):
        if getattr(e, "dropped", False):
            continue
        fid = getattr(e, "idov", None) or reg[e.label]
        img = dict(e.img)
        img["image_id"] = fid
        if fid in images:
            old = images[fid]
            for c in ("label_zh", "referent_category", "symbolism", "conventional_connotation", "allusion_source"):
                if old[c] != img[c]:
                    notes.append(f"image {fid}: {c} differs between entries: {old[c]!r} vs {img[c]!r} ({e})")
        else:
            img["wikidata_or_wordnet"] = wikidata.get(e.label, img.get("wikidata_or_wordnet", ""))
            images[fid] = img
        n = used[(e.poem, e.line, fid)] = used[(e.poem, e.line, fid)] + 1
        suf = "" if n == 1 else f"_{n}"
        rid_zh = f"{e.poem}_zh_L{e.line}_{fid}{suf}"
        rid_en = f"{e.poem}_en_L{(e.en['line_id'].split('_L')[1] if e.en else e.line)}_{fid}{suf}"
        rrid = f"{e.poem}_r_L{e.line}_{fid}{suf}"
        if e.zh:
            z = dict(e.zh)
            z.update(realization_id=rid_zh, text_id=f"{e.poem}_zh", line_id=f"{e.poem}_zh_L{e.line}", image_id=fid,
                     annotation_method=METHOD, annotator=ANNOTATOR)
            reals.append(z)
        if e.en:
            t = dict(e.en)
            t.update(realization_id=rid_en, text_id=f"{e.poem}_en", image_id=fid, annotation_method=METHOD, annotator=ANNOTATOR)
            reals.append(t)
        if e.rend:
            r = dict(e.rend)
            r.update(rendering_id=rrid, translation_id=f"{e.poem}_en", source_realization_id=rid_zh if e.zh else "",
                     target_realization_id=rid_en if e.en else "", annotation_method=METHOD, annotator=ANNOTATOR)
            rends.append(r)
    lines = []
    for r in rd("A", "lines"):  # canonical order and the full set of 20 poems
        pass
    canon = list(csv.DictReader(open(ROOT.parent / "data" / "lines.csv", encoding="utf-8")))
    for r in canon:
        r = dict(r)
        if r["line_id"] in final_lines:
            r.update(final_lines[r["line_id"]])
            if r["has_emotional_turn"] == "false":  # v0.3 section 8: write true only on the turn line
                r["has_emotional_turn"] = ""
        lines.append(r)
    lrs = []
    for src, r in sorted(final_lrs.items(), key=lambda t: (list(POEM_GROUP).index(t[0].split("_")[0]), int(t[0].split("_L")[1]))):
        r = dict(r)
        poem, n = src.split("_")[0], src.split("_L")[1]
        r.update(line_rendering_id=f"{poem}_lr_L{n}", annotation_method=METHOD, annotator=ANNOTATOR)
        lrs.append(r)
    data = ROOT.parent / "data"
    write("images", list(images.values()), cols["images"])
    write("realizations", reals, cols["realizations"])
    write("renderings", rends, cols["renderings"])
    write("lines", lines, cols["lines"])
    write("line_renderings", lrs, cols["line_renderings"])
    for n in ("poems", "translations", "translation_lines"):
        write(n, list(csv.DictReader(open(data / f"{n}.csv", encoding="utf-8"))), cols[n])
    return notes


def build(snapshot=None):
    """Assemble and patch the three groups. `snapshot`, if a dict, receives each entry's base values before patching."""
    import merge_patches as mp
    anns = load()
    entries, lines, lrs = [], {}, {}
    for g in GROUPS:
        es = assemble(anns, g)
        if snapshot is not None:
            for e in es:
                snapshot[id(e)] = clone(e)
        for p in mp.ENTRY_PATCHES.get(g, []):
            poem, line, key, ops = p
            if key == "+":  # add an entry copied from another annotator: ops = (annotator, key_in_that_annotator, extra ops)
                src, skey, extra = ops
                cand = [x for x in anns[src].entries if x.poem == poem and x.line == line and (skey in (x.label, x.surface) or skey in x.surface)]
                if len(cand) != 1:
                    raise KeyError(f"add {poem} L{line} {skey!r} from {src}: {len(cand)}")
                e = clone(cand[0])
                es.append(e)
                apply_ops(e, extra, anns)
                continue
            e = find(es, poem, line, key)
            apply_ops(e, ops, anns)
        for (poem, line, key), note in getattr(mp, "REND_NOTES", {}).items():
            if GROUP_OF[poem] == g:
                find(es, poem, line, key).rend["note"] = note
        for e in es:  # empty symbolism: group 2 -> NoSymbolism (adjudication rule); group 3 -> the other annotator's value
            if e.img["symbolism"] == "":
                if g == 2:
                    e.img["symbolism"] = "NoSymbolism"
                elif g == 3 and e.alt.get("A") and e.alt["A"].img["symbolism"]:
                    e.img["symbolism"] = e.alt["A"].img["symbolism"]
        for e in es:  # Wikidata: A filled it, B and C did not; take it from the aligned A entry when the labels differ
            if not e.img.get("wikidata_or_wordnet") and e.alt.get("A") and e.alt["A"].img.get("wikidata_or_wordnet"):
                e.img["wikidata_or_wordnet"] = e.alt["A"].img["wikidata_or_wordnet"]
        entries += es
        ls, lr = assemble_lines(anns, g)
        for p in mp.LINE_PATCHES.get(g, []):
            apply_line_patch(ls, lr, anns, p)
        lines.update(ls)
        lrs.update(lr)
    wikidata = {r["label_zh"]: r["wikidata_or_wordnet"] for r in anns["A"].img.values() if r["wikidata_or_wordnet"]}
    wikidata.update(mp.WIKIDATA)
    return entries, lines, lrs, anns, wikidata


def main():
    entries, lines, lrs, anns, wikidata = build()
    notes = emit(entries, lines, lrs, anns, wikidata)
    for n in notes:
        print("NOTE", n)
    print("written to", OUT)


if __name__ == "__main__":
    sys.path.insert(0, str(ROOT))
    main()
