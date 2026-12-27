#!/usr/bin/env python3
"""Write the catalogue as RDF Turtle on standard output.

A page's identifier, such as ri-1, is a plain key and no CURIE, so
`linkml-convert -t ttl` stops at the first one. This script gives the converter
the schema's own namespace as the base, and ri-1 becomes
https://w3id.org/lmodel/ai-governance-framework/ri-1.

With --linked it writes the linked form, where a page's citations are nodes too:
each is the entry's identifier under the namespace of its reference file.

Usage::

    python scripts/catalogue_rdf.py > aigf.ttl
    python scripts/catalogue_rdf.py --linked > aigf.linked.ttl
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

from linkml_runtime.dumpers import rdflib_dumper
from linkml_runtime.loaders import yaml_loader
from linkml_runtime.utils.schemaview import SchemaView
from rdflib import Graph

from ai_governance_framework.datamodel import ai_governance_framework as model

PACKAGE = Path(__file__).resolve().parent.parent / "src" / "ai_governance_framework"
SCHEMA = PACKAGE / "schema" / "ai_governance_framework.yaml"


def namespace(view: SchemaView) -> str:
    """The namespace the schema's own elements and the catalogue's pages share."""
    return view.schema.prefixes[view.schema.default_prefix].prefix_reference


def graph(linked: bool = False) -> Graph:
    """The catalogue of the schema's edition, or its linked form, as an RDF graph."""
    view = SchemaView(str(SCHEMA))
    form = ".linked" if linked else ""
    path = PACKAGE / "data" / f"aigf-{view.schema.version}{form}.yaml"
    root = model.AigfLinkedCatalogue if linked else model.AigfCatalogue
    catalogue = yaml_loader.load(str(path), target_class=root)
    base = namespace(view)
    dumped = rdflib_dumper.as_rdf_graph(
        catalogue, schemaview=view, prefix_map={"@base": base}
    )
    # The converter binds the base as a prefix named @base, which Turtle does
    # not allow, so the triples move to a graph that states it as the base.
    result = Graph(base=base, bind_namespaces="none")
    result.bind("schema", "http://schema.org/")
    result.bind("xsd", "http://www.w3.org/2001/XMLSchema#")
    for prefix, binding in view.schema.prefixes.items():
        if prefix.startswith("aigf_"):
            result.bind(prefix, binding.prefix_reference)
    for triple in dumped:
        result.add(triple)
    return result


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument(
        "--linked", action="store_true", help="Write the linked form of the catalogue"
    )
    args = parser.parse_args(argv)
    sys.stdout.write(graph(args.linked).serialize(format="turtle"))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
