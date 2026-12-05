# Worked examples

## OpenAPI

**Request** — With [the pull-request example catalog](pull-requests.json), find the operation that lists filenames and change metadata for a pull request.

**Expected answer** — Select `GET /repos/{owner}/{repo}/pulls/{pull_number}/files` (`listPullRequestFiles`). Its response includes `filename` and `status`. The path requires `owner` and `repo` strings and an integer `pull_number`, defined by `#/components/parameters/PullNumber`. The operation also accepts an optional integer `page` query parameter. The nearby `getPullRequest` operation covers the pull request itself.

## MCP

**Request** — With [the example MCP tool list](company-tools.json), identify the tool for listing a public company's institutional holders and state its inputs.

**Expected answer** — Use `list_institutional_holders`. The `inputSchema` requires a string `ticker` and permits an optional integer `limit`. `get_company_profile` returns general information. The provided definition has no response schema.

The example files are synthetic. They establish the stated contracts without live services.
