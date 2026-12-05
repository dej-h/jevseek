# JevSeek skills

## Agensi submission

Agensi delivers skill files to its connected agents. Its published rules require a skill that buyers can use with the delivered files, Agensi tools or familiar software they already use. The upload uses `jevseek-api-discovery`, which works on a supplied OpenAPI document or MCP tool list. It uses no JevSeek installation, MCP configuration, TypeSafe key or paid tool. The local MCP companion below is for direct installation in a coding agent. Confirm eligibility with Agensi before pursuing a listing that depends on the local server. [What you can sell](https://www.agensi.io/docs/what-you-can-sell) · [Packaging](https://www.agensi.io/docs/packaging) · [Terms §6.3a](https://www.agensi.io/terms)

From the repository root, build the upload from a clean checkout of the intended commit:

```bash
mkdir -p artifacts
git archive --format=zip --output=artifacts/jevseek-agensi.zip \
  --prefix=jevseek-api-discovery/ --add-file=LICENSE \
  HEAD:skills/jevseek-api-discovery
unzip -l artifacts/jevseek-agensi.zip
```

The archive should have one `SKILL.md` under `jevseek-api-discovery/`, the license, the catalog helper and its worked examples. Test the examples from the extracted archive in a local agent session before uploading. Agensi runs its own scan and review on upload. [Submission form](https://www.agensi.io/dashboard/submit) · [Submission guide](https://www.agensi.io/docs/submit-on-the-website) · [Review process](https://www.agensi.io/docs/review-and-approval)

### Listing draft

| Field | Copy |
| --- | --- |
| Name | JevSeek API Operation and Tool Finder |
| Summary | Find the API operation or MCP tool that matches a task and verify its required inputs from an OpenAPI document or exported tool list you provide. |
| Category | APIs & Backend |
| Tags | OpenAPI, MCP, API discovery, schema inspection |
| Pricing for initial listing | Free |
| Permissions | Read the supplied source and bundled examples. The optional helper runs locally with Python 3 and uses no network, credentials or external tools. |

**Description**

When you know what you need from an API but have an unfamiliar catalog, give your agent the capability and an OpenAPI document or exported MCP tool list. JevSeek starts with a compact shortlist, checks the selected entry against the supplied source, and reports the exact target, its required inputs and any missing evidence.

**What it does**

- Shortlist relevant operations or tools from a supplied catalog.
- Identify the exact API method and path or MCP tool name.
- Inspect required inputs and relevant optional fields from the source.
- Flag incomplete catalogs and references that need further verification.

**Example request**

> Using the included pull-request example catalog, find the operation that lists changed filenames and file status. Give me the exact path and required inputs.

The expected result is `GET /repos/{owner}/{repo}/pulls/{pull_number}/files`, with `owner`, `repo` and `pull_number` required and `page` optional.

**Known limitations**

The skill needs a supplied OpenAPI 3.0/3.1 document or exported MCP tool list. It analyzes the supplied source and stops after reporting the contract. The optional Python helper accepts JSON files. YAML and pasted excerpts use the agent's available reading tools.

## Local MCP companion

Install and connect JevSeek using the [coding-agent setup guide](coding-agents.md). Discovery through that server uses a TypeSafe key and sends the need and catalog descriptors to TypeSafe for billed ranking.

Copy the `skills/jevseek-mcp-discovery` directory into your agent's skill directory and start a fresh session. Codex loads user skills from `~/.agents/skills/`. Claude Code loads them from `~/.claude/skills/`. [Codex skills](https://learn.chatgpt.com/docs/build-skills) · [Claude Code skills](https://code.claude.com/docs/en/skills)

Give the agent your absolute OpenAPI path and ask it to use `jevseek-mcp-discovery` to find and inspect an operation. Check that the session uses `jevseek_discover` to shortlist and `jevseek_inspect` to verify the selected contract.
