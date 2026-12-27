#!/usr/bin/env python3
"""Write the catalogue as RDF Turtle on standard output.

A page's identifier, such as ri-1, is a plain key and no CURIE, so
`linkml-convert -t ttl` stops at the first one. This script gives the converter
the schema's own namespace as the base, and ri-1 becomes
https://w3id.org/lmodel/ai-governance-framework/ri-1.

Usage::

    python scripts/catalogue_rdf.py > aigf.ttl
"""

from __future__ import annotations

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


def graph() -> Graph:
    """The catalogue of the schema's edition as an RDF graph."""
    view = SchemaView(str(SCHEMA))
    path = PACKAGE / "data" / f"aigf-{view.schema.version}.yaml"
    catalogue = yaml_loader.load(str(path), target_class=model.AigfCatalogue)
    base = namespace(view)
    dumped = rdflib_dumper.as_rdf_graph(
        catalogue, schemaview=view, prefix_map={"@base": base}
    )
    # The converter binds the base as a prefix named @base, which Turtle does
    # not allow, so the triples move to a graph that states it as the base.
    result = Graph(base=base, bind_namespaces="none")
    result.bind("schema", "http://schema.org/")
    result.bind("xsd", "http://www.w3.org/2001/XMLSchema#")
    for triple in dumped:
        result.add(triple)
    return result


def main() -> int:
    sys.stdout.write(graph().serialize(format="turtle"))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
