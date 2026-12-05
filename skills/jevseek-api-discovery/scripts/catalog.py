"""Shortlist operations or tools in a local JSON catalog and read a selected field."""

import argparse
import json
import re
from pathlib import Path


HTTP_METHODS = {"get", "put", "post", "delete", "options", "head", "patch", "trace"}
READ_LIMIT = 8192


def pointer(*parts):
    return "".join("/" + str(part).replace("~", "~0").replace("/", "~1") for part in parts)


def entries(document):
    if isinstance(document, dict) and str(document.get("openapi", "")).startswith(("3.0.", "3.1.")):
        paths = document.get("paths", {})
        if not isinstance(paths, dict):
            raise ValueError("OpenAPI paths must be an object")
        for path, path_item in paths.items():
            if not path.startswith("/") or not isinstance(path_item, dict):
                continue
            for method, operation in path_item.items():
                if method in HTTP_METHODS and isinstance(operation, dict):
                    yield (
                        f"{method.upper()} {path}", pointer("paths", path, method),
                        operation.get("operationId"), operation.get("summary"), operation.get("description"),
                    )
        return

    base = ()
    if isinstance(document, dict):
        if isinstance(document.get("result"), dict):
            base = ("result",)
            document = document["result"]
        base += ("tools",)
        document = document.get("tools")
    if not isinstance(document, list):
        raise ValueError("Expected OpenAPI 3.0/3.1 or an exported MCP tool list")
    for index, tool in enumerate(document):
        if isinstance(tool, dict) and isinstance(tool.get("name"), str) and tool["name"]:
            yield tool["name"], pointer(*base, index), None, tool.get("title"), tool.get("description")
        else:
            raise ValueError(f"MCP tool at index {index} is missing a name")


def terms(*values):
    result = set()
    for value in values:
        if isinstance(value, str):
            words = re.sub(r"([a-z0-9])([A-Z])", r"\1 \2", value).lower()
            result.update(re.findall(r"[a-z0-9]+", words))
    return result


def shortlist(document, query, limit):
    query_terms = terms(query)
    if not query_terms:
        raise ValueError("Use search terms from the catalog, such as list pull request files")
    matches = []
    scanned = 0
    for target, location, operation_id, summary, description in entries(document):
        scanned += 1
        score = 2 * len(query_terms & terms(target, operation_id))
        score += len(query_terms & terms(summary, description))
        if score:
            label = summary if isinstance(summary, str) and summary else description
            row = {"target": target, "pointer": location}
            if isinstance(label, str):
                row["summary"] = " ".join(label.split())[:180]
            matches.append((-score, target, location, row))
    matches.sort(key=lambda match: match[:3])
    return {"scanned": scanned, "matches": [match[3] for match in matches[:limit]]}


def read(document, location):
    if not location.startswith("/"):
        raise ValueError("Use a JSON pointer starting with /, such as /paths")
    current = document
    for token in location[1:].split("/"):
        if re.search(r"~(?![01])", token):
            raise ValueError(f"Invalid JSON pointer escape in {location!r}")
        key = token.replace("~1", "/").replace("~0", "~")
        if isinstance(current, dict) and key in current:
            current = current[key]
        elif isinstance(current, list) and re.fullmatch(r"0|[1-9][0-9]*", key) and int(key) < len(current):
            current = current[int(key)]
        else:
            raise ValueError(f"No value at {location!r}")
    result = {"pointer": location, "value": current}
    if len(json.dumps(result)) < READ_LIMIT:
        return result
    if isinstance(current, dict):
        return {
            "too_large": True, "child_count": len(current),
            "example_children": [name for name in list(current)[:20] if len(json.dumps(name)) <= 120],
        }
    if isinstance(current, list):
        return {"too_large": True, "child_count": len(current)}
    return {"too_large": True}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    search = commands.add_parser("shortlist", help="rank catalog entries by search terms")
    search.add_argument("file", type=Path)
    search.add_argument("query")
    search.add_argument("--limit", type=int, choices=range(1, 9), default=3)
    inspect = commands.add_parser("read", help="read a selected JSON pointer")
    inspect.add_argument("file", type=Path)
    inspect.add_argument("pointer")
    args = parser.parse_args()
    try:
        with args.file.open(encoding="utf-8-sig") as source:
            document = json.load(source)
        if args.command == "shortlist":
            result = shortlist(document, args.query, args.limit)
        else:
            result = read(document, args.pointer)
        print(json.dumps(result))
    except (OSError, ValueError, RecursionError) as error:
        parser.exit(2, f"catalog: {error}\n")


if __name__ == "__main__":
    main()
