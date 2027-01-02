# Changelog

All notable changes to this project are documented here. The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

The `v0.0.0` tag is a baseline, not a release: it marks where versioning starts so the first real release is `0.1.0` rather than `1.0.0`. The schema stays below 1.0.0 until its shape settles, so a breaking change is a minor release.

## [Unreleased]

### Changed

- **The sidecar copies and the skills pin are at Knowledge Trust Ladder [v0.81.0](https://github.com/noelmcloughlin/knowledge-trust-ladder/compare/v0.80.0...v0.81.0).**

## [0.4.0] - 2026-12-27

### Added

- **The catalogue has a linked form, `aigf-v3.linked.yaml`, where each reference entry has an identifier such as `aigf_owasp_llm:llm01-2026` and a page names them in one list, `cites`.** `just build-linked-catalogue` writes it, and the generated SHACL shapes resolve every citation in its RDF graph.
- **`AigfDepartureList` models `tests/departures.yaml`, which a test now validates.**
- **`queries/superseded_citations.rq` finds each page that cites a superseded entry in the linked form's graph**, and a test holds its answer to the listed departures.
- **`AigfLinkedEntry` is a new class a knowledge concept may use as its type.** Add it to the *Known LOKF types* setting of the KTL plugins.
- **`just catalogue-rdf` prints the catalogue as RDF Turtle, with each page under the schema's namespace**, and `just catalogue-rdf --linked` its linked form. Tests hold both conversions.
- **`mitigates` maps closely to `airo:mitigatesRiskConcept`.**

### Changed

- **FINOS's tree is merged at commit [`55234c4`](https://github.com/finos/ai-governance-framework/compare/67b8c3257695d5ede09d262798bf28a0e58d4740...55234c4c9f438cd1a4f0119670ebefc19a73003f)**, which adds body text to mi-24 and changes no front matter, so the catalogue's records and the mappings stay the same.
- **The sidecar copies and the skills pin are at Knowledge Trust Ladder [v0.73.0](https://github.com/noelmcloughlin/knowledge-trust-ladder/compare/v0.71.0...v0.73.0), which mends the failing daily sync and brings the new website style.**
- **The sidecar copies and the skills pin are at Knowledge Trust Ladder [v0.80.0](https://github.com/noelmcloughlin/knowledge-trust-ladder/compare/v0.73.0...v0.80.0).**
- **The adapt copy names `superseded_by` as `aigf_superseded_by`, with its IRI unchanged, because LOKF's schema now has a slot of that name.**
- **`tests/departures.yaml` is a list of records, and names each superseded entry by its identifier in the linked form.**
- **Each class that uses `name` requires it in its own `slot_usage`**, so the slot no longer requires it for every class. No record changes.
- **`related_risks` and `related_mitigations` say that a link holds one way, as FINOS writes it.**

## [0.3.2] - 2026-11-30

### Fixed

- **An upstream-watch report too long for an issue is cut below GitHub's limit, and the whole report goes on the run's summary page.**

### Changed

- **The sidecar copies and the skills pin are at Knowledge Trust Ladder [v0.71.0](https://github.com/noelmcloughlin/knowledge-trust-ladder/compare/v0.66.0...v0.71.0).** The sync also brings the release's workflows, which a scheduled sync holds for a person.

## [0.3.1] - 2026-11-16

### Fixed

- **Each GitHub release carries its changelog section as its body**: semantic-release asks for the notes again after the changelog commit, and `changelog-release.mjs notes` now answers with the promoted section instead of the empty Unreleased one.

## [0.3.0] - 2026-11-16

### Added

- **`scorecard.yml` publishes this repository's OpenSSF Scorecard.**

### Changed

- **The knowledge website is built with Hugo from the ktl-website templates**, set by `website/site.toml`, in place of the Astro site.
- **The bundle's sidecar and the website's tools require Python 3.11 or later**, as KTL's templates do.
- **The release tools are in `.release/`**, outside `.github/`, where Dependabot's pull requests for them were refused.

### Security

- **The sidecar copies are at Knowledge Trust Ladder [v0.66.0](https://github.com/noelmcloughlin/knowledge-trust-ladder/blob/v0.66.0/CHANGELOG.md), and `.lokf/pyproject.toml` pins `ktl==0.66.0`**, which the librarian installs its skill from.

## [0.2.0] - 2026-11-07

### Added

- **The schema as RDF Turtle and the merged schema**, in `project/rdf/` and `project/linkml/`, from `just gen-rdf` and `just gen-merged-schema`.

## [0.1.1] - 2026-11-07

### Changed

- **The schema project moved from `linkml/` to `.linkml/`**, the sidecar layout, and `linkml_schema` at the root links to the schema's folder.
- **The bundle's schema files sit in `.lokf/schema/`**: `lokf.yaml` and the `lokf adapt` copy `ai-governance-framework.yaml`, as KTL v0.62.0 lays them out.

### Fixed

- **The knowledge librarian workflow can install its skill.** KTL v0.62.0's install step lists the skill in the checkout's `.git/info/exclude`, so FINOS's root `.gitignore` stays as upstream has it. Under v0.61.0 the workflow stopped before the agent ran.

### Security

- **The sidecar copies and the skills pin are at Knowledge Trust Ladder [v0.62.0](https://github.com/noelmcloughlin/knowledge-trust-ladder/compare/v0.61.0...v0.62.0).** The release changed the librarian, registrar, release, sync and website workflows, `.lokf/justfile`, `.lokf/scripts/knowledge-librarian.sh`, `.lokf/scripts/knowledge-preflight.sh`, `.lokf/scripts/knowledge-sync.sh`, and the site's `package.json`, lockfile and `scripts/sync.mjs` here.

## [0.1.0] - 2026-11-05

### Added

- **A schema of FINOS's own files**, with `Aigf` classes for the risks, mitigations and use cases, the reference files and the other data files, at FINOS's v3 of 2026-10-26. A reference file validates unchanged, and a page validates once the keys the schema's `aliases` list are renamed.
- **The catalogue**, `src/ai_governance_framework/data/aigf-v3.yaml`, which `scripts/build_catalogue.py` writes from FINOS's files, and tests that hold FINOS's cross references and each list to the schema.
- **`tests/departures.yaml`**, which lists where FINOS's files break a statement of FINOS's own.
- **A weekly watch** of FINOS's main and tags, against a list of every file of the pinned commit.
- **`.lokf/ai-governance-framework.yaml`, the schema's `lokf adapt` copy.** The knowledge release attaches it as `schema-<tag>-ai-governance-framework.yaml`.
- **The repository's Knowledge Trust Ladder (KTL) knowledge bundle and its sidecar automation**, from the KTL v0.61.0 templates with the lokf floor at 0.9.0, and a knowledge website that replaces the mkdocs site.
- **The governance files**: SECURITY.md, AI_COVENANT.md, NOTICE and the CONTRIBUTING checklist.

### Changed

- **The SSSOM sets now hold FINOS's citations.** There is one set per reference file, written from the front matter at the pinned commit, with `semapv:ManualMappingCuration` and FINOS as the provider. A row is a citation, not an equivalence. The sets named v2's `AIR-*` identifiers and called the rows LLM-based.
- **Pin linkml and linkml-runtime at 1.12.1.** PyPI publishing and the docs preview stay off.
- **A set carries an entry's title only where the cited work's terms allow it.** `LABEL_POSITIONS` in `scripts/build_sssom_mappings.py` records the position for each reference file, `iosco-supervisory-toolkit` joins `iso-42001` in naming each entry by key alone, every row names the file's address as `object_source`, and NOTICE lists the positions.
- **The upstream watch follows a redirect only to another https address of the GitHub API**, and refuses a manifest path that leaves FINOS's tree.

### Removed

- **The copy of IBM's ai-atlas-nexus 0.5.0, the data dumps built on it and the two empty SSSOM sets.** The schema declared nothing of its own, and the dumps named v2's identifiers. `git show e10791f` holds what went.

## [0.0.0] - 2026-11-05

### Added

- **The baseline**: this fork's merge of FINOS's v3 tree, which the `v0.0.0` tag marks.
