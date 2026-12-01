"""Validate the CSV tables in data/ before they are converted to Turtle.

Checks: expected columns, unique IDs, references between tables, line numbering,
controlled values against the ontology, true/false cells, the rendering rules
(same as the negative queries N1-N4), and copyright guards (short quotations only).

Usage (from the repository root):  python3 data/check_data.py [data_dir]
Exit status 1 if any error is found.
"""
import csv
import re
import sys
from pathlib import Path

from rdflib import Graph, Namespace, RDF

ROOT = Path(__file__).resolve().parent.parent
ONTOLOGY = ROOT / "ontology" / "imagery.ttl"
NS = Namespace("https://example.org/imagery#")

# table -> (columns, id column)
TABLES = {
    "poems": (["poem_id", "title_zh", "title_en_site", "poet_zh", "poet_en", "genre_zh", "line_count", "dynasty"], "poem_id"),
    "lines": (["line_id", "poem_id", "text_id", "line_no", "text_zh", "connection_mode", "connecting_device",
               "has_emotional_turn", "turn_description", "has_parallelism", "paradoxical_logic"], "line_id"),
    "translations": (["translation_id", "poem_id", "source_url", "translator", "translator_basis", "year", "license",
                      "retrieved_on"], "translation_id"),
    "translation_lines": (["line_id", "translation_id", "line_no", "aligns_to_line_id", "short_quote"], "line_id"),
    "images": (["image_id", "label_zh", "label_en", "referent_category", "symbolism", "conventional_connotation",
                "allusion_source", "wikidata_or_wordnet"], "image_id"),
    "realizations": (["realization_id", "text_id", "line_id", "image_id", "surface_form", "lang", "sensory_modality",
                      "presentation_mode", "contextual_tone", "annotation_method", "annotator", "note"], "realization_id"),
    "renderings": (["rendering_id", "translation_id", "source_realization_id", "target_realization_id", "outcome",
                    "symbolism_lost", "symbolism_explained", "annotation_method", "annotator", "note"], "rendering_id"),
    "line_renderings": (["line_rendering_id", "translation_id", "source_line_id", "target_line_id", "juxtaposition_broken",
                         "added_connective", "turn_lost", "parallelism_lost", "annotation_method", "annotator", "note"], "line_rendering_id"),
}

# (table, column) -> ontology class whose individuals are the allowed values (";" separates several)
CONTROLLED = {
    ("lines", "connection_mode"): "ConnectionMode",
    ("lines", "connecting_device"): "ConnectingDevice",
    ("lines", "paradoxical_logic"): "ParadoxicalLogic",
    ("images", "referent_category"): "ReferentCategory",
    ("images", "symbolism"): "SymbolismType",
    ("images", "conventional_connotation"): "Tone",
    ("realizations", "sensory_modality"): "SensoryModality",
    ("realizations", "presentation_mode"): "PresentationMode",
    ("realizations", "contextual_tone"): "Tone",
    ("realizations", "annotation_method"): "AnnotationMethod",
    ("renderings", "outcome"): "RenderingOutcome",
    ("renderings", "annotation_method"): "AnnotationMethod",
    ("line_renderings", "annotation_method"): "AnnotationMethod",
}
BOOLEANS = {
    ("lines", "has_emotional_turn"), ("lines", "has_parallelism"),
    ("renderings", "symbolism_lost"), ("renderings", "symbolism_explained"),
    ("line_renderings", "juxtaposition_broken"), ("line_renderings", "turn_lost"), ("line_renderings", "parallelism_lost"),
}
# columns that must be filled (table -> columns)
REQUIRED = {
    "poems": ["title_zh", "poet_zh", "poet_en", "line_count"],
    "lines": ["poem_id", "text_id", "line_no", "text_zh"],
    "translations": ["poem_id", "source_url", "translator_basis", "license"],
    "translation_lines": ["translation_id", "line_no"],
    "images": ["label_zh"],
    "realizations": ["text_id", "line_id", "image_id", "surface_form", "lang", "annotation_method", "annotator"],
    "renderings": ["translation_id", "outcome", "annotation_method", "annotator"],
    "line_renderings": ["translation_id", "source_line_id", "annotation_method", "annotator"],
}
MAX_QUOTE_WORDS = 8      # copyright guard: quotations from translations stay short
MAX_CONNECTIVE_WORDS = 3
CJK_ONLY = re.compile(r"^[㐀-鿿]+$")


def load_tables(data_dir):
    tables = {}
    for name, (cols, _) in TABLES.items():
        path = Path(data_dir) / f"{name}.csv"
        with open(path, newline="", encoding="utf-8-sig") as fh:
            reader = csv.DictReader(fh)
            tables[name] = {"header": reader.fieldnames or [],
                            "rows": [{k: (v or "").strip() for k, v in r.items() if k is not None} for r in reader]}
    return tables


def vocabulary(ontology=ONTOLOGY):
    g = Graph()
    g.parse(ontology, format="turtle")
    out = {}
    for cls in set(CONTROLLED.values()):
        out[cls] = {str(s).split("#")[1] for s in g.subjects(RDF.type, NS[cls])}
    return out


def words(text):
    return len(text.split())


def check_tables(tables, vocab=None):
    """Return a list of error strings (empty list = valid)."""
    vocab = vocab or vocabulary()
    errors = []

    def err(table, row, msg):
        rid = row.get(TABLES[table][1], "?") if row else "-"
        errors.append(f"{table}.csv [{rid}]: {msg}")

    # 1. header, unique ids, required cells
    ids = {}
    for name, (cols, idcol) in TABLES.items():
        t = tables[name]
        if t["header"] != cols:
            errors.append(f"{name}.csv: header is {t['header']}, expected {cols}")
            continue
        seen = set()
        for r in t["rows"]:
            for c in REQUIRED.get(name, []) + [idcol]:
                if not r.get(c):
                    err(name, r, f"missing value in '{c}'")
            if r.get(idcol) in seen:
                err(name, r, f"duplicate id '{r[idcol]}'")
            seen.add(r.get(idcol))
        ids[name] = seen
    if any(n not in ids for n in TABLES):
        return errors  # header problems: the rest would only add noise

    by_id = {n: {r[TABLES[n][1]]: r for r in tables[n]["rows"]} for n in TABLES}

    # 2. controlled values and booleans
    for (table, col), cls in CONTROLLED.items():
        for r in tables[table]["rows"]:
            for v in filter(None, (x.strip() for x in r[col].split(";"))):
                if v not in vocab[cls]:
                    err(table, r, f"'{v}' in '{col}' is not a {cls} value")
    for table, col in BOOLEANS:
        for r in tables[table]["rows"]:
            if r[col] not in ("", "true", "false"):
                err(table, r, f"'{col}' must be true, false or empty, got '{r[col]}'")

    # 3. poems, lines
    lines_by_poem = {}
    for r in tables["lines"]["rows"]:
        if r["poem_id"] and r["poem_id"] not in by_id["poems"]:
            err("lines", r, f"unknown poem_id '{r['poem_id']}'")
        if r["text_id"] and r["poem_id"] and r["text_id"] != f"{r['poem_id']}_zh":
            err("lines", r, f"text_id should be '{r['poem_id']}_zh'")
        if r["text_zh"] and not CJK_ONLY.match(r["text_zh"]):
            err("lines", r, "text_zh must contain Chinese characters only (no punctuation or spaces)")
        lines_by_poem.setdefault(r["poem_id"], []).append(r)
    for pid, p in by_id["poems"].items():
        ls = lines_by_poem.get(pid, [])
        nums = sorted(int(r["line_no"]) for r in ls if r["line_no"].isdigit())
        if nums != list(range(1, len(nums) + 1)):
            err("poems", p, f"line numbers are not 1..n: {nums}")
        if p["line_count"].isdigit() and int(p["line_count"]) != len(ls):
            err("poems", p, f"line_count {p['line_count']} but lines.csv has {len(ls)}")
    for r in tables["lines"]["rows"]:
        if r["line_no"] and not r["line_no"].isdigit():
            err("lines", r, f"line_no must be an integer, got '{r['line_no']}'")

    # 4. translations and their lines
    for r in tables["translations"]["rows"]:
        if r["poem_id"] and r["poem_id"] not in by_id["poems"]:
            err("translations", r, f"unknown poem_id '{r['poem_id']}'")
        if r["source_url"] and not r["source_url"].startswith("https://www.cn-poetry.com/"):
            err("translations", r, "source_url must be a cn-poetry.com address")
        if r["year"] and not re.fullmatch(r"\d{4}", r["year"]):
            err("translations", r, "year must be four digits")
    for r in tables["translation_lines"]["rows"]:
        if r["translation_id"] and r["translation_id"] not in by_id["translations"]:
            err("translation_lines", r, f"unknown translation_id '{r['translation_id']}'")
        if r["aligns_to_line_id"] and r["aligns_to_line_id"] not in by_id["lines"]:
            err("translation_lines", r, f"unknown aligns_to_line_id '{r['aligns_to_line_id']}'")
        if words(r["short_quote"]) > MAX_QUOTE_WORDS:
            err("translation_lines", r, f"short_quote has more than {MAX_QUOTE_WORDS} words (store short quotations only)")

    # 5. images, realizations
    for r in tables["images"]["rows"]:
        if r["wikidata_or_wordnet"] and not r["wikidata_or_wordnet"].startswith("http"):
            err("images", r, "wikidata_or_wordnet must be a URL")
    for r in tables["realizations"]["rows"]:
        if r["image_id"] and r["image_id"] not in by_id["images"]:
            err("realizations", r, f"unknown image_id '{r['image_id']}'")
        if r["lang"] not in ("zh", "en", ""):
            err("realizations", r, f"lang must be zh or en, got '{r['lang']}'")
        if r["lang"] == "zh":
            line = by_id["lines"].get(r["line_id"])
            if line is None:
                err("realizations", r, f"zh realization: line_id '{r['line_id']}' not in lines.csv")
            else:
                if r["text_id"] != line["text_id"]:
                    err("realizations", r, "text_id does not match the line's text")
                if r["surface_form"] and r["surface_form"] not in line["text_zh"]:
                    err("realizations", r, f"surface_form '{r['surface_form']}' does not occur in the line '{line['text_zh']}'")
        elif r["lang"] == "en":
            line = by_id["translation_lines"].get(r["line_id"])
            if line is None:
                err("realizations", r, f"en realization: line_id '{r['line_id']}' not in translation_lines.csv")
            elif r["text_id"] != line["translation_id"]:
                err("realizations", r, "text_id does not match the line's translation")
            if words(r["surface_form"]) > MAX_QUOTE_WORDS:
                err("realizations", r, f"surface_form has more than {MAX_QUOTE_WORDS} words")

    # 6. renderings (same rules as negative queries N1-N4)
    for r in tables["renderings"]["rows"]:
        src, tgt = r["source_realization_id"], r["target_realization_id"]
        if r["translation_id"] and r["translation_id"] not in by_id["translations"]:
            err("renderings", r, f"unknown translation_id '{r['translation_id']}'")
        for col, val, lang in (("source_realization_id", src, "zh"), ("target_realization_id", tgt, "en")):
            if val:
                real = by_id["realizations"].get(val)
                if real is None:
                    err("renderings", r, f"unknown {col} '{val}'")
                elif real["lang"] != lang:
                    err("renderings", r, f"{col} must be a {lang} realization")
                elif lang == "en" and real["text_id"] != r["translation_id"]:
                    err("renderings", r, "target realization belongs to a different translation")
        if not src and not tgt:
            err("renderings", r, "neither source nor target realization (N3)")
        if r["outcome"] == "Omitted" and tgt:
            err("renderings", r, "Omitted but has a target realization (N1)")
        if r["outcome"] == "Added" and src:
            err("renderings", r, "Added but has a source realization (N2)")
        if r["outcome"] not in ("Omitted", "Added", "") and not (src and tgt):
            err("renderings", r, f"{r['outcome']} needs both a source and a target realization")

    # 7. line renderings
    for r in tables["line_renderings"]["rows"]:
        if r["translation_id"] and r["translation_id"] not in by_id["translations"]:
            err("line_renderings", r, f"unknown translation_id '{r['translation_id']}'")
        if r["source_line_id"] and r["source_line_id"] not in by_id["lines"]:
            err("line_renderings", r, f"unknown source_line_id '{r['source_line_id']}'")
        if r["target_line_id"] and r["target_line_id"] not in by_id["translation_lines"]:
            err("line_renderings", r, f"unknown target_line_id '{r['target_line_id']}'")
        if words(r["added_connective"]) > MAX_CONNECTIVE_WORDS:
            err("line_renderings", r, f"added_connective has more than {MAX_CONNECTIVE_WORDS} words")
    return errors


def main(argv):
    data_dir = Path(argv[1]) if len(argv) > 1 else ROOT / "data"
    errors = check_tables(load_tables(data_dir))
    for e in errors:
        print("ERROR", e)
    n = sum(len(t["rows"]) for t in load_tables(data_dir).values())
    print(f"\n{len(errors)} error(s) in {n} rows." if errors else f"OK: {n} rows checked, no errors.")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
