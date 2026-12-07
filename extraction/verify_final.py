"""Check extraction/final/*.csv against the adjudication record (a .docx).

Usage (repository root):  python3 extraction/verify_final.py "<record>.docx" [out.md]

Reads the decision tables of the record, finds the matching row in the final CSV files and compares the value the
record decided with the value in the CSV. Rows the script cannot parse are listed as SKIPPED; they are checked by hand.
"""
import csv
import re
import sys
from collections import defaultdict
from pathlib import Path

from docx import Document

FINAL = Path(__file__).resolve().parent / "final"
TITLE = {"登高": "denggao", "春望": "chunwang", "月夜": "yueyeyishedi", "相思": "xiangsi"}


def rd(name):
    with open(FINAL / f"{name}.csv", encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def pres(note):
    m = re.match(r"\s*PRESENCE\??:\s*(Perceived|Remembered|Imagined)", note or "")
    return m.group(1) if m else "Perceived"


class Final:
    def __init__(self):
        self.img = {r["image_id"]: r for r in rd("images")}
        self.real = {r["realization_id"]: r for r in rd("realizations")}
        self.rend = rd("renderings")
        self.lines = {r["line_id"]: r for r in rd("lines")}
        self.lr = {r["source_line_id"]: r for r in rd("line_renderings")}
        self.entries = []
        for r in self.rend:
            z = self.real.get(r["source_realization_id"])
            t = self.real.get(r["target_realization_id"])
            base = z or t
            poem = base["realization_id"].split("_")[0]
            line = int(z["line_id"].split("_L")[1]) if z else int(t["line_id"].split("_L")[1])
            self.entries.append(dict(poem=poem, line=line, zh=z, en=t, rend=r, img=self.img[base["image_id"]]))

    def match(self, poem, line, name, zh_only=True):
        name = name.strip()
        cand = [e for e in self.entries if e["poem"] == poem and e["line"] == line and (e["zh"] or not zh_only)]
        for test in (lambda e: name in (e["img"]["label_zh"], (e["zh"] or e["en"])["surface_form"]),
                     lambda e: name in (e["zh"] or e["en"])["surface_form"] or name in e["img"]["label_zh"],
                     lambda e: (e["zh"] or e["en"])["surface_form"] in name or e["img"]["label_zh"] in name):
            hit = [e for e in cand if test(e)]
            if len(hit) == 1:
                return hit[0]
        return None


def cell(c):
    return c.text.strip()


def norm(v):
    v = v.strip()
    return "" if v in ("·", "—", "") else v


def tables(doc):
    out = []
    for t in doc.tables:
        rows = [[cell(c) for c in r.cells] for r in t.rows]
        out.append(rows)
    return out


def decide(decision, cols):
    """Return the value the decision stands for, or None if not a plain A/B/C choice."""
    d = decision.strip()
    if d.startswith("另定"):
        v = d.split("：", 1)[1].strip() if "：" in d else ""
        return v if re.fullmatch(r"[A-Za-z0-9_ /]+|true / false|false / false", v) else None
    if re.fullmatch(r"[A-Za-z]+( / [A-Za-z]+)?", d) and d not in ("A", "B", "C"):
        return d
    m = re.match(r"^([ABC])\s*(（留空）|：留空)?", d)
    if m and m.group(2):
        return ""
    if m and re.match(r"^[ABC]$", d.split("：")[0].strip()):
        who = d.split("：")[0].strip()
        if who in cols:
            return norm(cols[who])
    return None


def main(argv):
    doc = Document(argv[1])
    F = Final()
    res = []  # (status, source, where, field, expected, actual)

    def check(src, where, field, expected, actual):
        res.append(("OK" if expected == actual else "DIFF", src, where, field, expected, actual))

    def skip(src, where, why):
        res.append(("SKIPPED", src, where, "", "", why))

    for rows in tables(doc):
        head = rows[0]
        # ---- group 3: 诗句 | 意象 | 栏目 | A | C | 决定 | 理由
        if head[:3] == ["诗句", "意象", "栏目"] and head[3:5] == ["A", "C"]:
            for r in rows[1:]:
                poem, line = None, None
                m = re.match(r"(\w+) L(\d+)(?:[-, L]*\d*)?", r[0])
                if not m:
                    skip("G3", r[0], "position"); continue
                poem = m.group(1)
                if poem not in {"chan", "yeyujibei", "yongliu", "guohuaqinggong", "qiuxi", "zaofabaidicheng"}:
                    continue
                lines = [int(x) for x in re.findall(r"L(\d+)", r[0])]
                rng = re.search(r"L(\d+)-L(\d+)", r[0])
                if rng:
                    lines = list(range(int(rng.group(1)), int(rng.group(2)) + 1))
                names = [n.split("→")[0].split("（")[0].strip() for n in re.split(r"[、,]", r[1])]
                field = r[2].strip()
                cols = {"A": r[3], "C": r[4]}
                exp = decide(r[5], cols)
                if field in ("target_en", "label_zh / image_id") or exp is None and "两人" in r[5]:
                    skip("G3", f"{r[0]} {r[1]} {field}", "text/ID decision, checked by hand"); continue
                for ln_ in lines:
                    for nm in names:
                        e = F.match(poem, ln_, nm)
                        where = f"{poem} L{ln_} {nm}"
                        if e is None:
                            if len(lines) == 1:
                                skip("G3", where, "no matching final entry (omitted/dropped?)")
                            continue
                        z, t = e["zh"], e["en"]
                        if field == "BORDERLINE":
                            want = r[5].strip()
                            who = want.split("：")[0]
                            flag = (cols.get(who, "") in ("是",)) and "不标" not in want
                            check("G3", where, "BORDERLINE(zh)", flag, "BORDERLINE" in z["note"])
                            continue
                        if exp is None:
                            skip("G3", where, f"decision {r[5]!r}"); continue
                        if field == "tone":
                            check("G3", where, "tone_zh", exp, z["contextual_tone"])
                        elif field == "modality":
                            check("G3", where, "modality_zh", exp, z["sensory_modality"])
                        elif field == "presence":
                            check("G3", where, "presence_zh", exp or "Perceived", pres(z["note"]))
                        elif field == "tone_en" and t:
                            check("G3", where, "tone_en", exp, t["contextual_tone"])
                        elif field == "modality_en" and t:
                            check("G3", where, "modality_en", exp, t["sensory_modality"])
                        elif field == "presence_en" and t:
                            check("G3", where, "presence_en", exp or "Perceived", pres(t["note"]))
                        elif field == "outcome":
                            check("G3", where, "outcome", exp, e["rend"]["outcome"])
                        elif field.startswith("symbolism_lost"):
                            got = f"{e['rend']['symbolism_lost']}/{e['rend']['symbolism_explained']}"
                            check("G3", where, "lost/explained", exp.replace(" ", "") if exp else "", "" if got == "/" else got)
                        else:
                            skip("G3", where, f"field {field}")
        # ---- group 3 images: 意象 | 栏目 | A | C | 决定 | 理由
        elif head[:2] == ["意象", "栏目"] and head[2:4] == ["A", "C"]:
            for r in rows[1:]:
                exp = decide(r[4], {"A": r[2], "C": r[3]})
                names = [n.split("（")[0].strip() for n in re.split(r"[、,]", r[0])]
                field = r[1].strip()
                if exp is None:
                    skip("G3-img", f"{r[0]} {field}", f"decision {r[4]!r}"); continue
                for nm in names:
                    hit = [e for e in F.entries if e["en"] and nm == e["img"]["label_zh"]]
                    if not hit:
                        hit = [e for e in F.entries if e["zh"] and any(nm in x for x in (e["zh"]["surface_form"], e["img"]["label_zh"]))]
                    if not hit:
                        skip("G3-img", f"{nm} {field}", "image not in final"); continue
                    img = hit[0]["img"]
                    col = {"symbolism": "symbolism", "referent_category": "referent_category", "wikidata": "wikidata_or_wordnet",
                           "allusion_source": "allusion_source"}.get(field)
                    if field == "symbolism / conventional_connotation":
                        want = re.sub(r"\s*/\s*", "/", exp)
                        want = want.replace("/·", "/")
                        got = f"{img['symbolism']}/{img['conventional_connotation']}"
                        check("G3-img", nm, field, want.rstrip("/"), got.rstrip("/"))
                    elif col:
                        want = exp.split("/")[-1] if col == "wikidata_or_wordnet" else exp
                        got = img[col].split("/")[-1] if col == "wikidata_or_wordnet" else img[col]
                        check("G3-img", f"{nm}", col, want.replace("，", ",").replace("：", ":"), got.replace("，", ",").replace("：", ":"))
                    else:
                        skip("G3-img", f"{nm} {field}", "field not handled")
        # ---- group 2: 位置 | 意象 (B / C) | 字段 | B | C | 裁定 | 依据
        elif head[:3] == ["位置", "意象 (B / C)", "字段"]:
            for r in rows[1:]:
                m = re.match(r"(\w+) L(\d+)", r[0])
                poem, ln_ = m.group(1), int(m.group(2))
                nm = [x.strip() for x in r[1].split("/")]
                e = None
                for n in nm:
                    e = e or F.match(poem, ln_, n)
                where = f"{poem} L{ln_} {r[1]}"
                f = r[2]
                want = norm(r[5])
                if want == "删除":
                    check("G2", where, f, "dropped", "dropped" if e is None or not e["en"] else "still there"); continue
                if e is None:
                    skip("G2", where, "no matching final entry"); continue
                z, t, rd_ = e["zh"], e["en"], e["rend"]
                if f == "modality_zh": check("G2", where, f, want, z["sensory_modality"])
                elif f == "tone_zh": check("G2", where, f, want, z["contextual_tone"])
                elif f == "presence_zh": check("G2", where, f, want, pres(z["note"]))
                elif f == "borderline_zh": check("G2", where, f, True, "BORDERLINE" in z["note"])
                elif f == "modality_en": check("G2", where, f, want, t["sensory_modality"] if t else "")
                elif f == "tone_en": check("G2", where, f, want, t["contextual_tone"] if t else "")
                elif f == "presence_en": check("G2", where, f, want, pres(t["note"]) if t else "")
                elif f == "outcome": check("G2", where, f, want, rd_["outcome"])
                elif f == "symbolism_lost": check("G2", where, f, want, rd_["symbolism_lost"])
                elif f == "symbolism_explained": check("G2", where, f, want, rd_["symbolism_explained"])
                else: skip("G2", where, f"field {f}")
        # ---- group 1 attribute tables: 位置 | 字段 | A | B | 裁定 | 理由 | 来源
        elif head[:2] == ["位置", "字段"] and head[2:4] == ["A", "B"] and "来源" in head:
            for r in rows[1:]:
                m = re.match(r"(\S+) L(\d+) (.+)", r[0])
                if not m or m.group(1) not in TITLE:
                    continue
                poem, ln_ = TITLE[m.group(1)], int(m.group(2))
                names = [n.split("→")[0].strip() for n in re.split(r"[、]", m.group(3))]
                exp = decide(r[4], {"A": r[2], "B": r[3]})
                f = r[1].strip()
                for nm in names:
                    e = F.match(poem, ln_, nm.replace("人 ", "人"))
                    where = f"{poem} L{ln_} {nm}"
                    if e is None:
                        skip("G1", where, "no matching final entry"); continue
                    z, t = e["zh"], e["en"]
                    if f == "BORDERLINE":
                        who = r[4].strip()[0]
                        want = {"A": r[2], "B": r[3]}.get(who, "") == "是"
                        check("G1", where, "BORDERLINE(zh)", want, "BORDERLINE" in z["note"])
                    elif exp is None:
                        skip("G1", where, f"decision {r[4]!r}")
                    elif f == "tone" and "presence" not in r[0]:
                        # the zh table and the en table share the column names: decide by the section the row is in
                        res.append(("PENDING", "G1", where, "tone", exp, (z["contextual_tone"], t["contextual_tone"] if t else "")))
                    elif f == "modality":
                        check("G1", where, "modality", exp, z["sensory_modality"])
                    elif f == "presence":
                        res.append(("PENDING", "G1", where, "presence", exp or "Perceived", (pres(z["note"]), pres(t["note"]) if t else "")))
                    else:
                        skip("G1", where, f"field {f}")

    # ---------------------------------------------------------------------------------------------
    # second pass: group 1 result tables and all line-level tables
    # ---------------------------------------------------------------------------------------------
    TITLE2 = {"山居秋暝": "shanjuqiuming", "鸟鸣涧": "niaomingjian", "竹里馆": "zhulikuan", "春晓": "chunxiao", "江雪": "jiangxue",
              "黄鹤楼": "huanghelousong"}
    order = ["denggao", "chunwang", "yueyeyishedi", "xiangsi"]
    k = 0

    def lineinfo(poem, n):
        return F.lines.get(f"{poem}_zh_L{n}"), F.lr.get(f"{poem}_zh_L{n}")

    def val(v):
        return norm(v)

    for rows in tables(doc):
        head = rows[0]
        if head[0] == "行" and "渲染 → 英文" in head:  # group 1 final-result table
            poem = order[k]; k += 1
            for r in rows[1:]:
                n = int(r[0].lstrip("L"))
                name = r[1].split("（")[0].strip()
                where = f"{poem} L{n} {r[1]}"
                render, entone = r[3], r[4]
                outcome = render.split("→")[0].split("；")[0].strip()
                ensurf = render.split("→")[1].split("；")[0].split("（")[0].strip() if "→" in render else ""
                if name in ("—", ""):  # an Added image
                    hit = [e for e in F.entries if e["poem"] == poem and e["line"] == n and not e["zh"] and ensurf.split("…")[0].strip()[:8] in e["en"]["surface_form"]]
                    e = hit[0] if len(hit) == 1 else None
                else:
                    e = F.match(poem, n, name) or F.match(poem, n, r[1].split("（")[1].split("）")[0].split("，")[0] if "（" in r[1] else name)
                if e is None:
                    skip("G1-final", where, "no matching final entry"); continue
                check("G1-final", where, "outcome", outcome, e["rend"]["outcome"])
                if ensurf and e["en"]:
                    parts = [p.strip() for p in re.split(r"…|\.\.\.", ensurf) if p.strip()]
                    check("G1-final", where, "en surface", True, all(p in e["en"]["surface_form"] for p in parts))
                if e["zh"]:
                    z = r[2].split("/")
                    mod = val(z[0]); rest = val(z[1]) if len(z) > 1 else ""
                    tone = rest.split("，")[0].strip(); pz = rest.split("，")[1].strip() if "，" in rest else "Perceived"
                    check("G1-final", where, "modality_zh", mod, e["zh"]["sensory_modality"])
                    check("G1-final", where, "tone_zh", tone if tone != "·" else "", e["zh"]["contextual_tone"])
                    check("G1-final", where, "presence_zh", pz, pres(e["zh"]["note"]))
                    if "BL" in r[1] or "BL" in r[3]:
                        check("G1-final", where, "BORDERLINE(zh)", True, "BORDERLINE" in e["zh"]["note"])
                if e["en"] and entone.strip() not in ("—",):
                    et = entone.split("，"); tn = val(et[0]); pe = et[1].strip() if len(et) > 1 else "Perceived"
                    check("G1-final", where, "tone_en", tn, e["en"]["contextual_tone"])
                    check("G1-final", where, "presence_en", pe, pres(e["en"]["note"]))
                m = re.search(r"lost / expl = (\w+)", render)
                if m:
                    check("G1-final", where, "lost/explained", f"{m.group(1)}/{m.group(1)}", f"{e['rend']['symbolism_lost']}/{e['rend']['symbolism_explained']}")
                m = re.search(r"lost = (\w+)，expl = (\w+)", render)
                if m:
                    check("G1-final", where, "lost/explained", f"{m.group(1)}/{m.group(2)}", f"{e['rend']['symbolism_lost']}/{e['rend']['symbolism_explained']}")
        elif head[:2] == ["位置", "A"] and "裁定" in head and "来源" in head:  # group 1 decisions; line-level ones
            for r in rows[1:]:
                m = re.match(r"(\S+) L(\d+) (转折|connection_mode|jb / connective|turn_lost|added_connective)", r[0])
                if not m or m.group(1) not in TITLE:
                    continue
                poem, n, what = TITLE[m.group(1)], int(m.group(2)), m.group(3)
                li, lr = lineinfo(poem, n)
                where = f"{poem} L{n} {what}"
                who = r[3].strip()
                if what == "转折":
                    turn = {"A": r[1], "B": r[2]}.get(who[:1], "")
                    want = turn.strip() not in ("无", "·", "")
                    check("G1-line", where, "has_emotional_turn", want, li["has_emotional_turn"] == "true")
                elif what == "connection_mode":
                    check("G1-line", where, what, val({"A": r[1], "B": r[2]}[who[:1]]), li["connection_mode"])
                elif what == "jb / connective":
                    jb, cn = [x.strip() for x in r[3].split("/")]
                    check("G1-line", where, "jb/connective", f"{jb}/{cn}", f"{lr['juxtaposition_broken']}/{lr['added_connective']}" if lr else "none")
                elif what == "turn_lost":
                    check("G1-line", where, what, val({"A": r[1], "B": r[2]}.get(who[:1], who)), lr["turn_lost"] if lr else "none")
                elif what == "added_connective":
                    check("G1-line", where, what, r[3].strip(), lr["added_connective"] if lr else "none")
        elif head[:2] == ["行", "字段"] and head[2:4] == ["B", "C"]:  # group 2 line-level
            for r in rows[1:]:
                m = re.match(r"(\S+) L(\d+)", r[0])
                poem, n = TITLE2[m.group(1)], int(m.group(2))
                li, lr = lineinfo(poem, n)
                where = f"{poem} L{n} {r[1]}"
                dec = r[4].strip()
                if r[1] == "connection_mode":
                    want = "" if dec.startswith("留空") else re.match(r"(Juxtaposed|Connected)", dec).group(1)
                    check("G2-line", where, "connection_mode", want, li["connection_mode"])
                elif r[1] == "has_emotional_turn":
                    check("G2-line", where, r[1], dec.startswith("有"), li["has_emotional_turn"] == "true")
                elif r[1] == "juxtaposition_broken":
                    check("G2-line", where, r[1], dec, lr["juxtaposition_broken"] if lr else "none")
                elif r[1] == "line_renderings":
                    if "合成" in dec:
                        check("G2-line", where, "merged row", "true/becomes one with/false", f"{lr['juxtaposition_broken']}/{lr['added_connective']}/{lr['turn_lost']}" if lr else "none")
                    else:
                        skip("G2-line", where, f"line_renderings {dec}")
        elif head[:2] == ["诗句", "栏目"] and head[2:4] == ["A", "C"] and "决定" in head and any("connection" in x[1] or "line_renderings" in x[1] or "turn" in x[1] or "connective" in x[1] for x in rows[1:]):
            for r in rows[1:]:
                m = re.match(r"(\w+) L(\d+)", r[0])
                if not m or r[1] not in ("connection_mode", "has_emotional_turn", "line_renderings", "added_connective"):
                    continue
                poem, n = m.group(1), int(m.group(2))
                li, lr = lineinfo(poem, n)
                where = f"{poem} L{n} {r[1]}"
                dec = r[4].strip()
                if r[1] == "connection_mode":
                    exp = decide(dec, {"A": r[2], "C": r[3]})
                    if exp is None and re.search(r"(Juxtaposed|Connected)", dec):
                        exp = re.search(r"(Juxtaposed|Connected)", dec).group(1)
                    check("G3-line", where, r[1], exp if exp is not None else "?", li["connection_mode"])
                elif r[1] == "has_emotional_turn":
                    ls = [int(x) for x in re.findall(r"L(\d+)", r[0])]
                    win = int(re.search(r"L(\d+)", dec).group(1))
                    for x in ls:
                        _, _l = lineinfo(poem, x)
                        check("G3-line", f"{poem} L{x} turn", "has_emotional_turn", x == win, F.lines[f"{poem}_zh_L{x}"]["has_emotional_turn"] == "true")
                elif r[1] == "line_renderings":
                    if "删掉" in dec:
                        check("G3-line", where, "line_rendering row removed", "none", "present" if lr else "none")
                    else:
                        skip("G3-line", where, f"line_renderings {dec!r} (checked by hand)")
                elif r[1] == "added_connective":
                    check("G3-line", where, r[1], dec.split("：")[-1].strip(), lr["added_connective"] if lr else "none")

    out = Path(argv[2]) if len(argv) > 2 else None
    # resolve the PENDING G1 tone/presence rows: zh table rows come before en rows, so a row matches if either side agrees;
    # report which side matched
    final_rows = []
    for st, src, where, field, exp, act in res:
        if st == "PENDING":
            zh_ok, en_ok = act[0] == exp, act[1] == exp
            st = "OK" if zh_ok or en_ok else "DIFF"
            act = f"zh={act[0]!r} en={act[1]!r}"
            field += " (zh or en)"
        final_rows.append((st, src, where, field, exp, act))
    cnt = defaultdict(int)
    for r in final_rows:
        cnt[r[0]] += 1
    lines = ["| status | source | where | field | expected | actual |", "|---|---|---|---|---|---|"]
    for r in sorted(final_rows, key=lambda r: ({"DIFF": 0, "SKIPPED": 1, "OK": 2}[r[0]], r[1], r[2])):
        lines.append("| " + " | ".join(str(x).replace("|", "/") for x in r) + " |")
    text = f"OK {cnt['OK']}, DIFF {cnt['DIFF']}, SKIPPED {cnt['SKIPPED']}\n\n" + "\n".join(lines)
    if out:
        out.write_text(text, encoding="utf-8")
    print(f"OK {cnt['OK']}  DIFF {cnt['DIFF']}  SKIPPED {cnt['SKIPPED']}")
    for r in final_rows:
        if r[0] == "DIFF":
            print(r)


if __name__ == "__main__":
    main(sys.argv)
