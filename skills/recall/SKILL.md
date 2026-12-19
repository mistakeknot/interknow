---
name: recall
description: Deprecated compatibility shim redirecting to intermem:aleph-memory (recall mode).
---

# Knowledge Recall (Compatibility Shim)

> **Deprecated:** `interknow:recall` has been consolidated into **`intermem:aleph-memory`** (`recall` mode). Load and follow `intermem:aleph-memory` instead. The `qmd` MCP server and `config/knowledge/` store remain active in this plugin.

## Canonical Target

- **Primary skill:** `intermem:aleph-memory` (`recall` mode)

## Minimal Inline Fallback

Search `docs/solutions/` first via qmd MCP `query` (`searches`, `collections`, `limit`); on any qmd error, absence, or empty result, keyword-scan `docs/solutions/**/*.md` (excluding `archive/` and meta-docs), fall back to `${CLAUDE_PLUGIN_ROOT}/config/knowledge/*.md` only if empty, and rank top 5 matches by recency (`lastConfirmed`) and `provenance: independent`.
