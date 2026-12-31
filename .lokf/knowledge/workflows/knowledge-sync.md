---
type: Service
id: https://w3id.org/lmodel/ai-governance-framework/knowledge/workflows/knowledge-sync
genre: reference
title: Knowledge sync (knowledge-sync.yaml)
description: The daily workflow that keeps the sidecar's copies and the skills pin at the newest release of the KTL skills repository, and opens one pull request when the pin is behind.
resource: .github/workflows/knowledge-sync.yaml
sources:
  - id: knowledge-sync.yaml
    resource: .github/workflows/knowledge-sync.yaml
relatedTo:
  - https://w3id.org/lmodel/ai-governance-framework/knowledge/workflows/knowledge-librarian
generated:
  by: process:ktl-librarian
  at: "2026-12-31T13:26:23Z"
status: draft
---

# Knowledge sync (knowledge-sync.yaml)

The workflow is a copy of the KTL template.[^knowledge-sync.yaml]

[^knowledge-sync.yaml]: .github/workflows/knowledge-sync.yaml
