---
type: Service
id: https://w3id.org/lmodel/ai-governance-framework/knowledge/workflows/knowledge-website
genre: reference
title: Knowledge website (knowledge-website.yaml)
description: The workflow that builds `website/` on each pull request that touches its inputs and weekly, and deploys to GitHub Pages once `KNOWLEDGE_WEBSITE_ENABLED` is `true`.
resource: .github/workflows/knowledge-website.yaml
sources:
  - id: knowledge-website.yaml
    resource: .github/workflows/knowledge-website.yaml
about:
  - https://w3id.org/lmodel/ai-governance-framework/knowledge/services/documentation-site
generated:
  by: process:ktl-librarian
  at: "2026-12-31T13:26:23Z"
status: draft
---

# Knowledge website (knowledge-website.yaml)

The workflow is a copy of the KTL template. Its path filter names `website/`, `.lokf/`, the root `README.md`, `docs/`, `.linkml/` and more, so a change to `.linkml/README.md` reaches the site on the same push or pull request build, and only a path the filter does not name waits for the weekly rebuild or a manual run.[^knowledge-website.yaml]

[^knowledge-website.yaml]: .github/workflows/knowledge-website.yaml
