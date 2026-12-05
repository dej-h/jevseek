---
name: jevseek-mcp-discovery
description: Use an already configured JevSeek MCP server to discover and inspect an API operation or MCP tool from a known OpenAPI source or public Streamable HTTP MCP endpoint. Use when the capability is known and the target needs to be identified or verified.
license: MIT
---

# JevSeek MCP Discovery

Use the connected `jevseek_discover` and `jevseek_inspect` tools when searching a large or unfamiliar source. If the agent already has the right tool or contract, use it directly.

1. Identify the user's capability need and the exact source. Use an absolute OpenAPI JSON/YAML file path, a direct HTTPS OpenAPI URL, or a public unauthenticated Streamable HTTP MCP endpoint. The URL of a service's homepage or documentation index is insufficient.
2. Call `jevseek_discover` with `source`, `need` and `top_k: 3`. Use the user's wording without secrets, resource IDs or other irrelevant specifics. Discovery sends the need and eligible catalog descriptors to TypeSafe and makes billed calls. Use a source and need that can be shared with that provider.
3. Call `jevseek_inspect` with the same `source` and the selected match's exact `target`. If the target is already known, start here. If the response lists child names or an offset, open only the necessary fields using `part` or `offset`. If the source changed and the target disappeared, discover again.
4. Report the verified method/path or tool name, required inputs, and any incomplete details. If discovery errors or has no confident match, use available source-reading tools or ask for missing source evidence. Distinguish a source-derived result from a JevSeek match.

Example discovery arguments:

```json
{"source":"/absolute/path/openapi.json","need":"List filenames and change metadata for a pull request","top_k":3}
```

Example inspection arguments:

```json
{"source":"/absolute/path/openapi.json","target":"GET /repos/{owner}/{repo}/pulls/{pull_number}/files"}
```

Both tools return discovery or inspection data. Use the agent's usual tools for any separately requested action that the user authorizes.
