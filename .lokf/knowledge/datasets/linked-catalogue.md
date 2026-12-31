---
type: Dataset
id: https://w3id.org/lmodel/ai-governance-framework/knowledge/datasets/linked-catalogue
genre: reference
title: The linked catalogue
description: "`.linkml/src/ai_governance_framework/data/aigf-v3.linked.yaml`, the catalogue's linked form: each reference entry gets an identifier that holds across the files, and a page names its citations in one list, `cites`, so an entry's `successor` names another entry rather than a bare key."
resource: .linkml/src/ai_governance_framework/data/aigf-v3.linked.yaml
derivedFrom:
  - https://w3id.org/lmodel/ai-governance-framework/knowledge/datasets/finos-tree
dependsOn:
  - https://w3id.org/lmodel/ai-governance-framework/knowledge/datasets/ai-governance-framework-linkml-schema
relatedTo:
  - https://w3id.org/lmodel/ai-governance-framework/knowledge/datasets/catalogue
sources:
  - id: build_linked_catalogue.py
    resource: .linkml/scripts/build_linked_catalogue.py
    title: the docstring
    excerpt: "Each entry of a reference file has an identifier that holds across the files: the prefix the SSSOM sets bind for the file, a colon, and the entry's key. A page names those identifiers in one list, cites, where the catalogue keeps one list of keys for each file, and an entry names its successor the same way. Like the catalogue, it leaves the entries' titles in FINOS's files."
  - id: test_linked_catalogue.py
    resource: .linkml/tests/test_linked_catalogue.py
generated:
  by: process:ktl-librarian
  at: "2026-12-31T13:26:23Z"
status: draft
---

# The linked catalogue

`.linkml/scripts/build_linked_catalogue.py` writes the file from FINOS's files, with one change from the catalogue: each reference entry gets an identifier that holds across the files, the SSSOM prefix for its file and a colon and its key, and a page names those identifiers in one list, `cites`, where the catalogue keeps one list of keys for each file. An entry's `successor` names another entry the same way, and the file leaves each entry's title in FINOS's files, as the catalogue does.[^build_linked_catalogue.py]

`.linkml/tests/test_linked_catalogue.py` holds the file to the catalogue and the schema, validates it as `AigfLinkedCatalogue`, and checks its RDF graph against the generated SHACL shapes.[^test_linked_catalogue.py]

[^build_linked_catalogue.py]: .linkml/scripts/build_linked_catalogue.py, the docstring
[^test_linked_catalogue.py]: .linkml/tests/test_linked_catalogue.py
