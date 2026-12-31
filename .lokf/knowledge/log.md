# Change Log

## 2026-12-31

* **Changed**: the adapt copy's description now names `AigfLinkedEntry`, the third root class, and `superseded_by`, the sixth renamed field; `.lokf/schema/ai-governance-framework.yaml`'s own generator note lists both, added with the catalogue's linked form.
* **Changed**: names the `linkml_schema` symlink at the repository root, which `.linkml/CHANGELOG.md`'s 0.1.1 entry says links to this folder; the coverage sweep found the symlink cited nowhere.
* **Changed**: added `just build-linked-catalogue`, the third builder `.linkml/CONTRIBUTING.md` now lists beside `just build-catalogue` and `just build-mappings`.
* **Changed**: the pinned FINOS commit moved to `55234c4c`; `.linkml/scripts/check_upstream_release.py`'s `PINNED_COMMIT` now names it, and `.linkml/CHANGELOG.md`'s 0.4.0 entry says the merge only adds body text to mi-24 and changes no front matter.
* **Changed**: the skills pin moved from v0.61.0 to v0.80.0; `.lokf/pyproject.toml` now pins `ktl==0.80.0`, which `.lokf/uv.lock` locks.
* **Changed**: `.linkml/**` joined the workflow's path filter, so `.linkml/README.md` no longer waits for the weekly rebuild.
* **Changed**: the description now says daily; the workflow's own schedule is `cron: "10 4 * * *"`, each day, not weekly.
* **Changed**: the map now lists `.linkml/src/ai_governance_framework/queries` as a source and `linkml_schema` as an exclusion, the two tracked paths `knowledge-report.sh coverage` found under no named path, and names what `.lokf/` and `.release` yield, which the body's four buckets had left out.
* **Added**: The linked catalogue, `aigf-v3.linked.yaml`; `.linkml/CHANGELOG.md`'s 0.4.0 entry adds it, and `knowledge-report.sh coverage` named its neighbour file, the query over it, uncovered.
* **Added**: Find superseded citations, the how-to for the new `queries/superseded_citations.rq`; `knowledge-report.sh coverage` found the file under no concept's `resource` or `sources`.

## 2026-11-15

* **Changed**: sources and text follow the move of `.github/release` to `.release`.
* **Changed**: The concepts that cite the knowledge website describe the Hugo site that replaced the Astro one, set by `website/site.toml`.

## 2026-11-06

* **Changed**: `lokf.yaml` and `ai-governance-framework.yaml` moved into `.lokf/schema/`, where KTL v0.62.0 keeps a sidecar's schema files, and the concepts that name them follow.
* **Changed**: Knowledge sources map lists `.linkml/generators.yaml` in place of the `.linkml/.linkml` folder, which is gone.
* **Changed**: Generated artefacts cites the generators' settings at `.linkml/generators.yaml`, where they moved.

## 2026-11-05

* **Changed**: the schema project moved from `linkml/` to `.linkml/`, so each concept cites its files there.
* **Changed**: SSSOM sets of citations; a label is carried only where the cited work's terms allow it, and each row names its file's address.
* **Prose**: reworded 3 concept bodies in plain English. No fact, link, number or frontmatter changed.
* **Added**: FINOS AI Governance Framework.
* **Added**: FINOS's tree.
* **Added**: ai-governance-framework LinkML schema.
* **Added**: The catalogue.
* **Added**: SSSOM sets of citations.
* **Added**: The adapt copy.
* **Added**: Neighbours' adapt copies.
* **Added**: Example data.
* **Added**: Generated artefacts.
* **Added**: List of FINOS's files.
* **Added**: Departures from FINOS's own statements.
* **Added**: Why FINOS's tree stays at the root.
* **Added**: Where each part comes from.
* **Added**: Modelling choices.
* **Added**: What the model leaves out.
* **Added**: Mappings.
* **Added**: What no validator checks.
* **Added**: Lens.
* **Added**: Reference file.
* **Added**: Citation.
* **Added**: Adapt copy.
* **Added**: Document status.
* **Added**: Knowledge sources map.
* **Added**: Regenerate and test the schema.
* **Added**: Rebuild the catalogue and the SSSOM sets.
* **Added**: Take a new edition from FINOS.
* **Added**: Release the schema.
* **Added**: AI covenant.
* **Added**: Security policy.
* **Added**: Licence and attribution.
* **Added**: Documentation site.
* **Added**: Build and test (main.yaml).
* **Added**: Lint and docs (lint-and-docs.yaml).
* **Added**: Semantic release (semantic-release.yml).
* **Added**: Upstream watch (upstream-watch.yaml).
* **Added**: Validate references (validate-references.yml).
* **Added**: Knowledge librarian (knowledge-librarian.yaml).
* **Added**: Knowledge registrar (knowledge-registrar.yaml).
* **Added**: Knowledge release (knowledge-release.yaml).
* **Added**: Knowledge sync (knowledge-sync.yaml).
* **Added**: Knowledge website (knowledge-website.yaml).
* **Added**: Prompt Injection.
* **Added**: Agent Action Authorization Bypass.
* **Added**: Tool Chain Manipulation and Injection.
* **Added**: Tool Chain Validation and Sanitization.
* **Added**: Credit Risk Analysis.
* **Added**: Customer PII data.
* **Removal**: the sidecar's Example Service A, now that real concepts stand in its place.
* **Removal**: the sidecar's Example Service B.
* **Initialization**: Scaffolded the LOKF bundle for ai-governance-framework with placeholder
  services. Real concepts to follow.
