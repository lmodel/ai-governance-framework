"""Holds the linked form of the catalogue to the catalogue, the schema and its
own links."""

import copy
import importlib.util
from functools import lru_cache
from pathlib import Path

import pyshacl
import pytest
import yaml
from aigf_rules import citation_slot, items, linked_faults, superseded_citations
from linkml.validator import validate
from rdflib import RDF, Graph, URIRef

ROOT = Path(__file__).parent.parent
PACKAGE = ROOT / "src" / "ai_governance_framework"
CATALOGUE = PACKAGE / "data" / "aigf-v3.yaml"
LINKED = PACKAGE / "data" / "aigf-v3.linked.yaml"
SCHEMA = PACKAGE / "schema" / "ai_governance_framework.yaml"
SHAPES = ROOT / "project" / "shacl" / "ai_governance_framework.shacl.ttl"
QUERY = PACKAGE / "queries" / "superseded_citations.rq"
DEPARTURES = ROOT / "tests" / "departures.yaml"
NAMESPACE = "https://w3id.org/lmodel/ai-governance-framework/"


def _script(name):
    path = ROOT / "scripts" / f"{name}.py"
    spec = importlib.util.spec_from_file_location(f"{name}_under_test", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


@lru_cache(maxsize=1)
def _catalogue():
    return yaml.safe_load(CATALOGUE.read_text(encoding="utf-8"))


@lru_cache(maxsize=1)
def _linked():
    return yaml.safe_load(LINKED.read_text(encoding="utf-8"))


@lru_cache(maxsize=1)
def _graph():
    return _script("catalogue_rdf").graph(linked=True)


def _conforms(graph):
    conforms, _, _ = pyshacl.validate(graph, shacl_graph=Graph().parse(SHAPES))
    return conforms


def test_the_linked_form_is_what_the_builder_writes():
    """The committed file equals what FINOS's files give, byte for byte."""
    assert _script("build_linked_catalogue").main(["--check"]) == 0


def test_the_linked_form_validates():
    report = validate(_linked(), str(SCHEMA), "AigfLinkedCatalogue")
    assert not report.results, [r.message for r in report.results[:5]]


def test_the_linked_form_breaks_no_rule():
    assert linked_faults(_linked()) == []


def test_the_schema_binds_each_file_the_prefix_of_its_sssom_set():
    """An entry's identifier expands to the IRI its SSSOM set gives the same key."""
    prefixes = yaml.safe_load(SCHEMA.read_text(encoding="utf-8"))["prefixes"]
    sssom = _script("build_sssom_mappings")
    bound = {
        sssom.object_prefix(index["reference_file"]): (
            f"{sssom.NAMESPACE}references/{index['reference_file']}/"
        )
        for index in _catalogue()["reference_indexes"]
    }
    assert {k: v for k, v in prefixes.items() if k.startswith("aigf_")} == bound


def test_the_linked_form_gives_back_the_catalogue():
    """The two forms state the same facts: sorting a page's identifiers by file
    gives the catalogue's lists of keys, and each file's entries are its index."""
    catalogue, linked = _catalogue(), _linked()
    stems = [index["reference_file"] for index in catalogue["reference_indexes"]]
    prefix = {"aigf_" + stem.replace("-", "_"): stem for stem in stems}
    for page, record in zip(items(catalogue), items(linked), strict=True):
        back = {key: value for key, value in record.items() if key != "cites"}
        for identifier in record.get("cites") or []:
            head, key = identifier.split(":", 1)
            back.setdefault(citation_slot(prefix[head]), []).append(key)
        assert back == page, page["item_id"]
    for index in catalogue["reference_indexes"]:
        stem = index["reference_file"]
        entries = [
            e for e in linked["reference_entries"] if e["reference_file"] == stem
        ]
        assert [e["entry_id"].split(":", 1)[1] for e in entries] == index["entry_keys"]
        assert {e["lens"] for e in entries} == {index["lens"]}
    rest = set(catalogue) - {"reference_indexes", "risks", "mitigations", "use_cases"}
    for key in rest:
        assert linked[key] == catalogue[key], key


def test_the_successors_are_the_reference_files():
    """An entry names a successor exactly where FINOS's file writes superseded_by."""
    references = _script("build_catalogue").reference_files()
    stated = {
        f"aigf_{stem.replace('-', '_')}:{key}": (
            f"aigf_{stem.replace('-', '_')}:{entry['superseded_by']}"
        )
        for stem, reference in references.items()
        for key, entry in reference["entries"].items()
        if entry.get("superseded_by")
    }
    written = {
        entry["entry_id"]: entry["successor"]
        for entry in _linked()["reference_entries"]
        if "successor" in entry
    }
    assert written == stated


def test_the_linked_form_holds_no_reference_entry_titles():
    """An entry appears by identifier alone, since a file's titles may be another
    publisher's headings."""
    for entry in _linked()["reference_entries"]:
        assert set(entry) <= {"entry_id", "reference_file", "lens", "successor"}


def test_every_citation_is_a_node_of_the_graph():
    """In RDF each entry is a node under its file's namespace, and what a page
    cites is one of them."""
    graph = _graph()
    entries = set(graph.subjects(RDF.type, URIRef(NAMESPACE + "AigfLinkedEntry")))
    assert len(entries) == len(_linked()["reference_entries"])
    assert all(str(node).startswith(NAMESPACE + "references/") for node in entries)
    cited = set(graph.objects(None, URIRef(NAMESPACE + "cites")))
    assert cited and cited <= entries


def test_the_generated_shapes_hold_the_linked_form():
    """The SHACL shapes the schema generates accept the graph, so the schema
    itself resolves every citation, cross-reference and successor."""
    assert _conforms(_graph())


@pytest.mark.parametrize(
    ("subject", "slot", "target"),
    [
        ("ri-1", "cites", "references/owasp-llm/not-there"),
        ("mi-1", "mitigates", "ri-999"),
        ("references/owasp-llm/llm01-2026", "successor", "references/owasp-llm/gone"),
    ],
)
def test_the_generated_shapes_refuse_a_link_to_nothing(subject, slot, target):
    graph = Graph()
    for triple in _graph():
        graph.add(triple)
    graph.add(
        (
            URIRef(NAMESPACE + subject),
            URIRef(NAMESPACE + slot),
            URIRef(NAMESPACE + target),
        )
    )
    assert not _conforms(graph)


def _listed_departures():
    departures = yaml.safe_load(DEPARTURES.read_text(encoding="utf-8"))
    return {d["departing_page"]: d["cites"] for d in departures["superseded_citations"]}


def test_the_linked_form_finds_the_superseded_citations():
    """A page that cites a retired entry is found from the linked form alone, and
    the pages found are the listed departures."""
    assert superseded_citations(_linked()) == _listed_departures()


def test_the_query_finds_the_superseded_citations():
    """The SPARQL query beside the data gives the same answer over the graph."""
    found = {}
    for page, entry, successor in _graph().query(QUERY.read_text(encoding="utf-8")):
        assert (entry, URIRef(NAMESPACE + "successor"), successor) in _graph()
        found.setdefault(str(page).removeprefix(NAMESPACE), set()).add(str(entry))
    prefixes = yaml.safe_load(SCHEMA.read_text(encoding="utf-8"))["prefixes"]
    listed = {
        page: {prefixes[c.split(":", 1)[0]] + c.split(":", 1)[1] for c in cited}
        for page, cited in _listed_departures().items()
    }
    assert found == listed


BASE = {
    "reference_entries": [
        {
            "entry_id": "aigf_owasp_llm:a",
            "reference_file": "owasp-llm",
            "lens": "threat",
        },
        {
            "entry_id": "aigf_owasp_llm:b",
            "reference_file": "owasp-llm",
            "lens": "threat",
            "successor": "aigf_owasp_llm:a",
        },
    ],
    "risks": [{"item_id": "ri-1", "cites": ["aigf_owasp_llm:a"]}],
}


def _planted(change):
    linked = copy.deepcopy(BASE)
    change(linked)
    return linked


def test_the_base_breaks_no_linked_rule():
    assert linked_faults(BASE) == []


@pytest.mark.parametrize(
    "change",
    [
        lambda d: d["risks"][0]["cites"].append("aigf_owasp_llm:c"),
        lambda d: d["risks"][0]["cites"].append("aigf_owasp_llm:a"),
        lambda d: d["risks"][0].update(owasp_llm_references=["a"]),
        lambda d: d["reference_entries"].append(dict(d["reference_entries"][0])),
        lambda d: d["reference_entries"][0].update(reference_file="owasp-ml"),
        lambda d: d["reference_entries"][1].update(successor="aigf_owasp_llm:c"),
    ],
)
def test_a_linked_rule_finds_a_planted_fault(change):
    assert linked_faults(_planted(change))
