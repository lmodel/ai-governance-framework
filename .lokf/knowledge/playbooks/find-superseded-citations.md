---
type: Playbook
id: https://w3id.org/lmodel/ai-governance-framework/knowledge/playbooks/find-superseded-citations
genre: how-to
title: Find superseded citations
description: How to list every page that cites a reference entry with a successor, with `just catalogue-rdf --linked` and the query beside the linked catalogue, `.linkml/src/ai_governance_framework/queries/superseded_citations.rq`.
resource: .linkml/src/ai_governance_framework/queries/superseded_citations.rq
about:
  - https://w3id.org/lmodel/ai-governance-framework/knowledge/glossary/reference-file
dependsOn:
  - https://w3id.org/lmodel/ai-governance-framework/knowledge/datasets/linked-catalogue
relatedTo:
  - https://w3id.org/lmodel/ai-governance-framework/knowledge/datasets/departures
sources:
  - id: superseded_citations.rq
    resource: .linkml/src/ai_governance_framework/queries/superseded_citations.rq
    excerpt: SELECT ?page ?entry ?successor
generated:
  by: process:ktl-librarian
  at: "2026-12-31T13:26:23Z"
status: draft
---

# Find superseded citations

Run `just catalogue-rdf --linked` from `.linkml/` to print the catalogue's linked form as RDF Turtle, then run this query over it to list every page, the entry it cites and that entry's successor.[^superseded_citations.rq]

`.linkml/tests/test_linked_catalogue.py` holds the query's answer to `tests/departures.yaml`'s listed departures, both read straight and over the query.[^superseded_citations.rq]

[^superseded_citations.rq]: .linkml/src/ai_governance_framework/queries/superseded_citations.rq
