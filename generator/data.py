"""Machine-readable views of the Zoo: linked data (JSON-LD, Turtle), plain JSON, Markdown, llms.txt, sitemap.

Every IRI is derived from the site base URL and a bibliography key or vocabulary slug, and resolves to a
page or file of the site:
  dataset   {base}#dataset
  entry     {base}all.html#{key}
  concept   {base}{term page}#term
  scheme    {base}{kind page}#scheme
  property  {base}data/dslzoo.jsonld#{name}
Only dslzoo.bib entries are included; candidates are not part of the Zoo.
"""
import html
import json
import re

import rdflib

SCHEMA_CONTEXT = {
    "@vocab": "https://schema.org/",
    "skos": "http://www.w3.org/2004/02/skos/core#",
    "dcterms": "http://purl.org/dc/terms/",
    "rdf": "http://www.w3.org/1999/02/22-rdf-syntax-ns#",
    "rdfs": "http://www.w3.org/2000/01/rdf-schema#",
}
ZOO_PROPERTIES = {
    "tool": "Language workbench or tool used to implement the language.",
    "formalism": "Formalism underlying the language.",
    "download": "Where the language implementation can be downloaded.",
}


def text(markup):
    """Vocabulary texts are HTML; the data files carry plain text."""
    return " ".join(html.unescape(re.sub(r"<[^>]+>", "", markup)).split())


def _context(base):
    context = dict(SCHEMA_CONTEXT)
    context["zoo"] = f"{base}data/dslzoo.jsonld#"
    return context


def term_iri(base, term):
    return f"{base}{term.page}#term"


def entry_node(base, e, kinds):
    node = {
        "@id": f"{base}all.html#{e.key}",
        "@type": "ScholarlyArticle",
        "identifier": e.key,
        "name": e.title,
        # @list keeps the author order in RDF
        "author": {"@list": [{"@type": "Person", "name": n} for n in e.authors.split(", ") if n and n != "et al."]},
    }
    if e.year:
        node["datePublished"] = str(e.year)
    if e.venue:
        node["isPartOf"] = {"@type": "CreativeWork", "name": e.venue}
    if e.link:
        node["url"] = e.link
        if e.link.startswith("https://doi.org/"):
            node["sameAs"] = e.link
    if e.website:
        node["mainEntityOfPage"] = e.website
    about = [{"@id": term_iri(base, t)} for kind in kinds.values() for t in e.terms[kind.key] if t.page]
    if about:
        node["about"] = about
    for name in ("tool", "formalism", "download"):
        value = getattr(e, name)
        if value and value.lower() not in ("unknown", "none"):
            node[f"zoo:{name}"] = value
    return node


def dataset_node(base, count, built):
    return {
        "@id": f"{base}#dataset",
        "@type": "Dataset",
        "name": "Robotics DSL Zoo",
        "description": "An annotated bibliography of domain-specific languages in robotics and automation technology, "
                       "classified by robotics subdomain, architectures-and-programming discipline and development phase.",
        "url": base,
        "dateModified": built,
        "variableMeasured": f"{count} publications",
        "citation": "https://doi.org/10.6092/JOSER_2016_07_01_p75",
        "distribution": [
            {"@type": "DataDownload", "encodingFormat": fmt, "contentUrl": f"{base}data/{name}"}
            for fmt, name in (
                ("application/ld+json", "dslzoo.jsonld"), ("text/turtle", "dslzoo.ttl"),
                ("application/json", "entries.json"), ("text/markdown", "dslzoo.md"),
            )
        ] + [{"@type": "DataDownload", "encodingFormat": "application/x-bibtex",
              "contentUrl": "https://github.com/corlab/dslzoo/blob/master/dslzoo.bib"}],
    }


def graph(base, entries, kinds, built):
    nodes = [dataset_node(base, len(entries), built)]
    for kind in kinds.values():
        scheme = f"{base}{kind.page}#scheme"
        nodes.append({"@id": scheme, "@type": "skos:ConceptScheme", "skos:prefLabel": kind.label,
                      "skos:definition": text(kind.intro), "skos:hasTopConcept": [{"@id": term_iri(base, t)} for t in kind.terms]})
        for t in kind.terms:
            nodes.append({"@id": term_iri(base, t), "@type": "skos:Concept", "skos:prefLabel": t.name,
                          "skos:definition": text(t.description), "skos:inScheme": {"@id": scheme},
                          "skos:topConceptOf": {"@id": scheme}})
    for name, comment in ZOO_PROPERTIES.items():
        nodes.append({"@id": f"zoo:{name}", "@type": "rdf:Property",
                      "rdfs:label": name, "rdfs:comment": comment})
    nodes += [entry_node(base, e, kinds) for e in entries]
    return {"@context": _context(base), "@graph": nodes}


def plain_entry(e, kinds):
    return {
        "key": e.key, "title": e.title, "authors": e.authors, "year": e.year, "venue": e.venue, "link": e.link,
        "website": e.website, "download": e.download, "formalism": e.formalism, "tool": e.tool,
        **{kind.key: e.names(kind.key) for kind in kinds.values()},
    }


def markdown(entries, kinds, base):
    lines = ["# Robotics DSL Zoo - all publications", "",
             f"{len(entries)} publications. Site: {base}. Citable states: {base}versions.html", ""]
    for e in entries:
        lines.append(f"## {e.title} ({e.year or 'n.d.'})")
        lines.append("")
        lines.append(f"- Key: `{e.key}`")
        lines.append(f"- Authors: {e.authors}")
        if e.venue:
            lines.append(f"- Venue: {e.venue}")
        if e.link:
            lines.append(f"- Link: {e.link}")
        for kind in kinds.values():
            if names := e.names(kind.key):
                lines.append(f"- {kind.label}: {', '.join(names)}")
        for label, value in (("Tool", e.tool), ("Formalism", e.formalism), ("Website", e.website)):
            if value:
                lines.append(f"- {label}: {value}")
        lines.append("")
    return "\n".join(lines)


def llms_txt(base, kinds, count):
    lines = [
        "# Robotics DSL Zoo", "",
        f"> An annotated bibliography of {count} publications on domain-specific languages (DSLs) in robotics and "
        "automation, classified by robotics subdomain, architectures-and-programming discipline and development phase. "
        "Companion to the SIMPAR 2014 and JOSER 2016 surveys; the citable, pinned states are listed on the versions page.",
        "",
        "## Data", "",
        f"- [All publications as Markdown]({base}data/dslzoo.md): one section per publication with its classification",
        f"- [All publications as JSON]({base}data/entries.json): plain records",
        f"- [Linked data, JSON-LD]({base}data/dslzoo.jsonld): schema.org entries, SKOS concept schemes for the classification",
        f"- [Linked data, Turtle]({base}data/dslzoo.ttl): the same graph",
        "", "## Classification", "",
    ]
    lines += [f"- [{k.nav}]({base}{k.page}): {text(k.intro).split('. ')[0]}." for k in kinds.values()]
    lines += ["", "## Optional", "",
              f"- [Index]({base}all.html): all publications in one table",
              f"- [Versions and stable references]({base}versions.html): citable states of the surveys",
              f"- [Candidates]({base}candidates.html): proposed additions under review, not part of the Zoo", ""]
    return "\n".join(lines)


def sitemap(base, pages, built):
    urls = "\n".join(f"  <url><loc>{base}{p}</loc><lastmod>{built}</lastmod></url>" for p in pages)
    return f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{urls}\n</urlset>\n'


def write_all(out, base, entries, kinds, built, pages):
    """Write the data files; returns the JSON-LD dataset node for embedding in the home page."""
    data = out / "data"
    data.mkdir(exist_ok=True)
    doc = graph(base, entries, kinds, built)
    text = json.dumps(doc, ensure_ascii=False, indent=1)
    (data / "dslzoo.jsonld").write_text(text, encoding="utf-8", newline="\n")
    g = rdflib.Graph()
    g.parse(data=text, format="json-ld")  # also checks that the JSON-LD is valid RDF
    g.bind("schema", "https://schema.org/")
    g.bind("skos", "http://www.w3.org/2004/02/skos/core#")
    g.bind("zoo", f"{base}data/dslzoo.jsonld#")
    (data / "dslzoo.ttl").write_text(g.serialize(format="turtle"), encoding="utf-8", newline="\n")
    (data / "entries.json").write_text(
        json.dumps([plain_entry(e, kinds) for e in entries], ensure_ascii=False, indent=1), encoding="utf-8", newline="\n")
    (data / "dslzoo.md").write_text(markdown(entries, kinds, base), encoding="utf-8", newline="\n")
    (out / "llms.txt").write_text(llms_txt(base, kinds, len(entries)), encoding="utf-8", newline="\n")
    (out / "sitemap.xml").write_text(sitemap(base, pages, built), encoding="utf-8", newline="\n")
    (out / "robots.txt").write_text(f"User-agent: *\nAllow: /\n\nSitemap: {base}sitemap.xml\n", encoding="utf-8", newline="\n")
    embed = {"@context": _context(base), **doc["@graph"][0]}
    return json.dumps(embed, ensure_ascii=False).replace("</", "<\\/"), len(g)
