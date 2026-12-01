"""Convert the CSV tables in data/ into Turtle (data/imagery-data.ttl).

The tables are validated first (data/check_data.py); nothing is written if there
are errors. Empty cells produce no triple. The output imports ../ontology/imagery.ttl.

Usage (from the repository root):
    python3 data/csv_to_rdf.py [data_dir] [output.ttl]
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from check_data import ROOT, check_tables, load_tables  # noqa: E402

from rdflib import Graph, Literal, Namespace, URIRef  # noqa: E402
from rdflib.namespace import DCTERMS, FOAF, OWL, RDF, RDFS, SKOS, XSD  # noqa: E402

NS = Namespace("https://example.org/imagery#")
DATA = "https://example.org/data/"
ONTOLOGY_IRI = URIRef("https://example.org/imagery")


def iri(kind, local):
    return URIRef(f"{DATA}{kind}/{local}")


def slug(text):
    return re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")


def values(cell):
    return [v.strip() for v in cell.split(";") if v.strip()]


def boolean(cell):
    return Literal(cell == "true", datatype=XSD.boolean)


def build_graph(tables):
    g = Graph()
    for prefix, ns in (("", NS), ("dcterms", DCTERMS), ("foaf", FOAF), ("owl", OWL), ("rdfs", RDFS),
                       ("skos", SKOS), ("xsd", XSD)):
        g.bind(prefix, ns)
    g.bind("poem", Namespace(DATA + "poem/"))
    g.bind("line", Namespace(DATA + "line/"))
    g.bind("img", Namespace(DATA + "image/"))
    g.bind("per", Namespace(DATA + "person/"))
    g.bind("txt", Namespace(DATA + "text/"))
    g.bind("tr", Namespace(DATA + "translation/"))
    g.bind("real", Namespace(DATA + "realization/"))
    g.bind("rend", Namespace(DATA + "rendering/"))
    g.bind("lrend", Namespace(DATA + "linerendering/"))

    onto = URIRef("https://example.org/imagery-data")
    g.add((onto, RDF.type, OWL.Ontology))
    g.add((onto, RDFS.label, Literal("Imagery in Tang poems: annotation data (generated from data/*.csv)", lang="en")))
    g.add((onto, OWL.imports, ONTOLOGY_IRI))

    persons = {}

    def person(zh, en):
        key = slug(en)
        node = iri("person", key)
        if key not in persons:
            persons[key] = node
            g.add((node, RDF.type, FOAF.Person))
            if zh:
                g.add((node, RDFS.label, Literal(zh, lang="zh")))
            g.add((node, RDFS.label, Literal(en, lang="en")))
        return node

    def provenance(node, row):
        if row.get("annotation_method"):
            g.add((node, NS.annotationMethod, NS[row["annotation_method"]]))
        if row.get("annotator"):
            g.add((node, NS.annotator, Literal(row["annotator"])))
        if row.get("note"):
            g.add((node, NS.annotationNote, Literal(row["note"])))

    # poems and source texts
    src_text = {}
    for r in tables["poems"]["rows"]:
        poem = iri("poem", r["poem_id"])
        g.add((poem, RDF.type, NS.Poem))
        g.add((poem, RDFS.label, Literal(r["title_zh"], lang="zh")))
        if r["title_en_site"]:
            g.add((poem, RDFS.label, Literal(r["title_en_site"], lang="en")))
        g.add((poem, NS.author, person(r["poet_zh"], r["poet_en"])))
        if r["genre_zh"]:
            g.add((poem, NS.genre, Literal(r["genre_zh"])))
    for r in tables["lines"]["rows"]:
        poem = iri("poem", r["poem_id"])
        text = iri("text", r["text_id"])
        if r["text_id"] not in src_text:
            src_text[r["text_id"]] = text
            g.add((text, RDF.type, NS.SourceText))
            g.add((poem, NS.hasText, text))
        line = iri("line", r["line_id"])
        g.add((line, RDF.type, NS.Line))
        g.add((text, NS.hasLine, line))
        g.add((line, NS.lineNumber, Literal(int(r["line_no"]), datatype=XSD.integer)))
        g.add((line, NS.text, Literal(r["text_zh"], lang="zh")))
        if r["connection_mode"]:
            g.add((line, NS.connectionMode, NS[r["connection_mode"]]))
        for d in values(r["connecting_device"]):
            g.add((line, NS.connectingDevice, NS[d]))
        if r["has_emotional_turn"]:
            g.add((line, NS.hasEmotionalTurn, boolean(r["has_emotional_turn"])))
        if r["turn_description"]:
            g.add((line, NS.turnDescription, Literal(r["turn_description"])))
        if r["has_parallelism"]:
            g.add((line, NS.hasParallelism, boolean(r["has_parallelism"])))
        for p in values(r["paradoxical_logic"]):
            g.add((line, NS.paradoxicalLogic, NS[p]))

    # translations and their (quoted) lines
    for r in tables["translations"]["rows"]:
        tr = iri("translation", r["translation_id"])
        g.add((tr, RDF.type, NS.Translation))
        g.add((tr, NS.translationOf, iri("poem", r["poem_id"])))
        g.add((iri("poem", r["poem_id"]), NS.hasText, tr))
        g.add((tr, DCTERMS.source, URIRef(r["source_url"])))
        g.add((tr, DCTERMS.license, URIRef(r["license"])))
        if r["retrieved_on"]:
            g.add((tr, DCTERMS.date, Literal(r["retrieved_on"], datatype=XSD.date)))
        if r["translator"]:
            g.add((tr, NS.translator, person("", r["translator"])))
        if r["translator_basis"]:
            g.add((tr, RDFS.comment, Literal(r["translator_basis"], lang="en")))
        if r["year"]:
            g.add((tr, NS.year, Literal(r["year"], datatype=XSD.gYear)))
    for r in tables["translation_lines"]["rows"]:
        line = iri("line", r["line_id"])
        tr = iri("translation", r["translation_id"])
        g.add((line, RDF.type, NS.Line))
        g.add((tr, NS.hasLine, line))
        g.add((line, NS.lineNumber, Literal(int(r["line_no"]), datatype=XSD.integer)))
        if r["aligns_to_line_id"]:
            g.add((line, NS.alignsTo, iri("line", r["aligns_to_line_id"])))
        if r["short_quote"]:
            g.add((line, NS.text, Literal(r["short_quote"], lang="en")))

    # image concepts
    for r in tables["images"]["rows"]:
        img = iri("image", r["image_id"])
        g.add((img, RDF.type, NS.Image))
        g.add((img, RDFS.label, Literal(r["label_zh"], lang="zh")))
        if r["label_en"]:
            g.add((img, RDFS.label, Literal(r["label_en"], lang="en")))
        if r["referent_category"]:
            g.add((img, NS.referentCategory, NS[r["referent_category"]]))
        if r["symbolism"]:
            g.add((img, NS.symbolism, NS[r["symbolism"]]))
        if r["conventional_connotation"]:
            g.add((img, NS.conventionalConnotation, NS[r["conventional_connotation"]]))
        if r["allusion_source"]:
            g.add((img, NS.allusionSource, Literal(r["allusion_source"])))
        if r["wikidata_or_wordnet"]:
            g.add((img, SKOS.closeMatch, URIRef(r["wikidata_or_wordnet"])))

    # realizations
    for r in tables["realizations"]["rows"]:
        node = iri("realization", r["realization_id"])
        g.add((node, RDF.type, NS.ImageRealization))
        g.add((node, NS.inLine, iri("line", r["line_id"])))
        g.add((node, NS.realizesImage, iri("image", r["image_id"])))
        g.add((node, NS.surfaceForm, Literal(r["surface_form"], lang=r["lang"])))
        if r["sensory_modality"]:
            g.add((node, NS.sensoryModality, NS[r["sensory_modality"]]))
        if r["presentation_mode"]:
            g.add((node, NS.presentationMode, NS[r["presentation_mode"]]))
        if r["contextual_tone"]:
            g.add((node, NS.contextualTone, NS[r["contextual_tone"]]))
        provenance(node, r)

    # renderings
    for r in tables["renderings"]["rows"]:
        node = iri("rendering", r["rendering_id"])
        g.add((node, RDF.type, NS.ImageRendering))
        g.add((node, NS.inTranslation, iri("translation", r["translation_id"])))
        if r["source_realization_id"]:
            g.add((node, NS.sourceRealization, iri("realization", r["source_realization_id"])))
        if r["target_realization_id"]:
            g.add((node, NS.targetRealization, iri("realization", r["target_realization_id"])))
        g.add((node, NS.outcome, NS[r["outcome"]]))
        if r["symbolism_lost"]:
            g.add((node, NS.symbolismLost, boolean(r["symbolism_lost"])))
        if r["symbolism_explained"]:
            g.add((node, NS.symbolismExplained, boolean(r["symbolism_explained"])))
        provenance(node, r)

    for r in tables["line_renderings"]["rows"]:
        node = iri("linerendering", r["line_rendering_id"])
        g.add((node, RDF.type, NS.LineRendering))
        g.add((node, NS.inTranslation, iri("translation", r["translation_id"])))
        g.add((node, NS.sourceLine, iri("line", r["source_line_id"])))
        if r["target_line_id"]:
            g.add((node, NS.targetLine, iri("line", r["target_line_id"])))
        if r["juxtaposition_broken"]:
            g.add((node, NS.juxtapositionBroken, boolean(r["juxtaposition_broken"])))
        if r["added_connective"]:
            g.add((node, NS.addedConnective, Literal(r["added_connective"], lang="en")))
        if r["turn_lost"]:
            g.add((node, NS.turnLost, boolean(r["turn_lost"])))
        if r["parallelism_lost"]:
            g.add((node, NS.parallelismLost, boolean(r["parallelism_lost"])))
        provenance(node, r)
    return g


def convert(data_dir, out_path):
    """Validate, convert and write. Returns (errors, triple_count)."""
    tables = load_tables(data_dir)
    errors = check_tables(tables)
    if errors:
        return errors, 0
    g = build_graph(tables)
    g.serialize(destination=out_path, format="turtle")
    return [], len(g)


def main(argv):
    data_dir = Path(argv[1]) if len(argv) > 1 else ROOT / "data"
    out = Path(argv[2]) if len(argv) > 2 else data_dir / "imagery-data.ttl"
    errors, n = convert(data_dir, out)
    if errors:
        for e in errors:
            print("ERROR", e)
        print(f"\n{len(errors)} error(s); nothing written.")
        return 1
    print(f"Wrote {out} ({n} triples).")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
