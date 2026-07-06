#!/usr/bin/env python3
"""Generate Markdown documentation for the Lolzteam Market API from market.json.

The OpenAPI 3.1 spec in ``market.json`` is the single source of truth. Running
this script rewrites everything under ``docs/`` so the documentation never
drifts from the spec.

Usage:
    python3 scripts/generate_docs.py [--spec market.json] [--out docs]
"""

from __future__ import annotations

import argparse
import json
import re
from collections import OrderedDict
from pathlib import Path
from typing import Any


# --------------------------------------------------------------------------- #
# Spec loading and $ref resolution
# --------------------------------------------------------------------------- #

class Spec:
    """Thin wrapper around the parsed OpenAPI document with $ref resolution."""

    def __init__(self, doc: dict[str, Any]):
        self.doc = doc

    def resolve(self, node: Any) -> Any:
        """Follow a single local ``$ref`` if present; otherwise return node."""
        if isinstance(node, dict) and "$ref" in node:
            return self.lookup(node["$ref"])
        return node

    def lookup(self, ref: str) -> Any:
        if not ref.startswith("#/"):
            raise ValueError(f"Only local refs are supported, got: {ref}")
        target: Any = self.doc
        for part in ref[2:].split("/"):
            part = part.replace("~1", "/").replace("~0", "~")
            target = target[part]
        return target

    SCHEMA_PREFIX = "#/components/schemas/"

    def ref_name(self, node: Any) -> str | None:
        """Return the schema name if ``node`` refs a named schema, else None.

        Only ``#/components/schemas/<Name>`` refs are treated as named models.
        Refs that point elsewhere (e.g. ``.../parameters/x/schema``) are not
        models and must be resolved and rendered inline instead.
        """
        if isinstance(node, dict) and "$ref" in node:
            ref = node["$ref"]
            if ref.startswith(self.SCHEMA_PREFIX):
                return ref[len(self.SCHEMA_PREFIX):]
        return None


# --------------------------------------------------------------------------- #
# Markdown helpers
# --------------------------------------------------------------------------- #

_METHOD_ORDER = ["get", "post", "put", "patch", "delete", "head", "options"]


def gh_slug(text: str) -> str:
    """Approximate GitHub's heading-anchor algorithm."""
    text = text.strip().lower()
    text = text.replace("`", "")
    # Drop anything that is not a word char, space or hyphen.
    text = re.sub(r"[^\w\- ]", "", text)
    text = text.replace(" ", "-")
    return text


class Anchors:
    """Track heading anchors within a file to reproduce GitHub's -1/-2 suffixes."""

    def __init__(self) -> None:
        self._seen: dict[str, int] = {}

    def register(self, heading: str) -> str:
        base = gh_slug(heading)
        count = self._seen.get(base, 0)
        self._seen[base] = count + 1
        return base if count == 0 else f"{base}-{count}"


def cell(text: Any) -> str:
    """Escape a value for use inside a Markdown table cell."""
    if text is None:
        return ""
    s = str(text)
    s = s.replace("|", "\\|")
    s = re.sub(r"\r?\n", "<br>", s)
    return s.strip()


def code(text: Any) -> str:
    return f"`{text}`"


def literal(value: Any) -> str:
    """Render a JSON scalar the way it appears in JSON, not Python."""
    if value is None:
        return "null"
    if value is True:
        return "true"
    if value is False:
        return "false"
    return str(value)


# Enum lists on some category-search filters carry thousands of values (every
# Fortnite skin, every Steam gift). Listing them all would make cells unreadable
# and balloon the files, so long enums are truncated with a count of the rest.
MAX_ENUM_SHOWN = 60


def format_enum_values(values: list[Any]) -> str:
    shown = ", ".join(code(literal(v)) for v in values[:MAX_ENUM_SHOWN])
    remaining = len(values) - MAX_ENUM_SHOWN
    if remaining > 0:
        shown += f", … and {remaining} more"
    return shown


def type_str(spec: Spec, schema: Any, link_models: bool = True) -> str:
    """Return a compact human-readable type for a schema node."""
    if schema is None:
        return "any"
    name = spec.ref_name(schema)
    if name:
        if link_models:
            return f"[{name}](models.md#{gh_slug(name)})"
        return name
    # A ref that is not a named schema (e.g. into a parameter's schema):
    # resolve it and render the underlying type inline.
    if isinstance(schema, dict) and "$ref" in schema:
        return type_str(spec, spec.lookup(schema["$ref"]), link_models)
    if not isinstance(schema, dict):
        return "any"

    # Composed schemas.
    for key in ("anyOf", "oneOf", "allOf"):
        if key in schema:
            parts = [type_str(spec, s, link_models) for s in schema[key]]
            joiner = " & " if key == "allOf" else " \\| "
            return joiner.join(dict.fromkeys(parts))

    t = schema.get("type")
    if isinstance(t, list):
        return " \\| ".join(t)
    if t == "array":
        items = schema.get("items")
        return f"array<{type_str(spec, items, link_models)}>"
    if t == "object" or ("properties" in schema and t is None):
        return "object"
    if t:
        fmt = schema.get("format")
        return f"{t} ({fmt})" if fmt else t
    if "enum" in schema:
        return "string"
    return "any"


def constraints(schema: dict[str, Any]) -> list[str]:
    """Collect validation constraints from a schema into short strings."""
    out: list[str] = []
    if not isinstance(schema, dict):
        return out
    if "enum" in schema:
        out.append(f"one of: {format_enum_values(schema['enum'])}")
    mapping = [
        ("minimum", "min"),
        ("maximum", "max"),
        ("exclusiveMinimum", "min (excl)"),
        ("exclusiveMaximum", "max (excl)"),
        ("minLength", "minLen"),
        ("maxLength", "maxLen"),
        ("minItems", "minItems"),
        ("maxItems", "maxItems"),
        ("pattern", "pattern"),
    ]
    for key, label in mapping:
        if key in schema:
            val = schema[key]
            out.append(f"{label}: {code(val) if key == 'pattern' else val}")
    if schema.get("uniqueItems"):
        out.append("unique items")
    if "default" in schema:
        out.append(f"default: {code(literal(schema['default']))}")
    # Enum inside array items.
    items = schema.get("items")
    if isinstance(items, dict) and "enum" in items:
        out.append(f"items one of: {format_enum_values(items['enum'])}")
    return out


def describe_param(spec: Spec, param: dict[str, Any]) -> str:
    schema = param.get("schema", {})
    desc = param.get("description") or schema.get("description") or ""
    extra = constraints(schema)
    if extra:
        joined = "; ".join(extra)
        desc = f"{desc}<br>_{joined}_" if desc else f"_{joined}_"
    return cell(desc)


# --------------------------------------------------------------------------- #
# Operation collection
# --------------------------------------------------------------------------- #

def collect_operations(spec: Spec):
    """Return ``(tag_order, {tag: [operation, ...]})`` preserving spec order."""
    tag_order: list[str] = []
    by_tag: "OrderedDict[str, list[dict]]" = OrderedDict()
    for path, item in spec.doc.get("paths", {}).items():
        shared = item.get("parameters", [])
        for method in _METHOD_ORDER:
            if method not in item:
                continue
            op = item[method]
            tags = op.get("tags") or ["Uncategorized"]
            tag = tags[0]
            if tag not in by_tag:
                by_tag[tag] = []
                tag_order.append(tag)
            by_tag[tag].append(
                {
                    "path": path,
                    "method": method.upper(),
                    "op": op,
                    "shared_params": shared,
                }
            )
    return tag_order, by_tag


def merged_params(spec: Spec, entry: dict[str, Any]) -> list[dict[str, Any]]:
    """Resolve and order an operation's parameters (path params first)."""
    raw = list(entry["shared_params"]) + list(entry["op"].get("parameters", []))
    resolved = [spec.resolve(p) for p in raw]
    path_params = [p for p in resolved if p.get("in") == "path"]
    query_params = [p for p in resolved if p.get("in") == "query"]
    other = [p for p in resolved if p.get("in") not in ("path", "query")]
    return path_params + query_params + other


# --------------------------------------------------------------------------- #
# Renderers
# --------------------------------------------------------------------------- #

def render_params_table(spec: Spec, params: list[dict[str, Any]]) -> list[str]:
    if not params:
        return ["_No parameters._", ""]
    lines = [
        "| Name | In | Type | Required | Description |",
        "| --- | --- | --- | --- | --- |",
    ]
    for p in params:
        schema = p.get("schema", {})
        required = "yes" if p.get("required") else "no"
        lines.append(
            f"| {code(p.get('name',''))} | {p.get('in','')} | "
            f"{type_str(spec, schema)} | {required} | {describe_param(spec, p)} |"
        )
    lines.append("")
    return lines


def render_object_properties(spec: Spec, schema: dict[str, Any]) -> list[str]:
    props = schema.get("properties", {})
    if not props:
        return []
    required = set(schema.get("required", []))
    lines = [
        "| Property | Type | Required | Description |",
        "| --- | --- | --- | --- |",
    ]
    for name, prop in props.items():
        resolved = spec.resolve(prop) if spec.ref_name(prop) is None else prop
        desc = ""
        if isinstance(resolved, dict):
            desc = resolved.get("description", "")
            extra = constraints(resolved)
            if extra:
                joined = "; ".join(extra)
                desc = f"{desc}<br>_{joined}_" if desc else f"_{joined}_"
        req = "yes" if name in required else "no"
        lines.append(
            f"| {code(name)} | {type_str(spec, prop)} | {req} | {cell(desc)} |"
        )
    lines.append("")
    return lines


_COMPOSITION = [
    ("oneOf", "One of the following"),
    ("anyOf", "Any of the following"),
    ("allOf", "All of the following"),
]


def render_schema_body(spec: Spec, schema: Any) -> list[str]:
    """Render a schema's body: composition, object table, array or scalar."""
    if not isinstance(schema, dict):
        return [f"Type: {type_str(spec, schema)}", ""]

    for key, label in _COMPOSITION:
        if key in schema:
            lines = [f"_{label}:_", ""]
            for i, variant in enumerate(schema[key], 1):
                resolved = variant
                if spec.ref_name(variant) is None:
                    resolved = spec.resolve(variant)
                title = resolved.get("title") if isinstance(resolved, dict) else None
                header = f"Variant {i}" + (f" — {title}" if title else "")
                lines.append(f"_{header}_")
                lines.append("")
                lines.extend(render_schema_body(spec, resolved))
            return lines

    if schema.get("properties"):
        return ["Type: `object`", "", *render_object_properties(spec, schema)]

    if schema.get("type") == "array":
        lines = [f"Type: array of {type_str(spec, schema.get('items'))}", ""]
        extra = constraints(schema)
        if extra:
            lines += ["_" + "; ".join(extra) + "_", ""]
        return lines

    lines = [f"Type: {type_str(spec, schema)}", ""]
    extra = constraints(schema)
    if extra:
        lines += ["_" + "; ".join(extra) + "_", ""]
    return lines


def render_request_body(spec: Spec, op: dict[str, Any]) -> list[str]:
    body = op.get("requestBody")
    if not body:
        return []
    body = spec.resolve(body)
    lines = ["**Request body**", ""]
    if body.get("required"):
        lines.append("_Required._")
        lines.append("")
    content = body.get("content", {})
    for mime, media in content.items():
        lines.append(f"Content-Type: {code(mime)}")
        lines.append("")
        schema = media.get("schema", {})
        name = spec.ref_name(schema)
        if name:
            lines.append(f"Schema: {type_str(spec, schema)}")
            lines.append("")
            continue
        resolved = spec.resolve(schema)
        if isinstance(resolved, dict) and resolved.get("properties"):
            lines.extend(render_object_properties(spec, resolved))
        else:
            lines.append(f"Schema: {type_str(spec, resolved)}")
            lines.append("")
    return lines


def _json_block(value: Any, limit: int = 1600) -> list[str]:
    text = json.dumps(value, indent=2, ensure_ascii=False)
    if len(text) > limit:
        text = text[:limit].rstrip() + "\n  ... (truncated)"
    return ["```json", text, "```", ""]


def render_responses(spec: Spec, op: dict[str, Any]) -> list[str]:
    responses = op.get("responses", {})
    if not responses:
        return []
    lines = ["**Responses**", ""]
    for status, resp in responses.items():
        resolved = spec.resolve(resp)
        desc = resolved.get("description", "")
        lines.append(f"**`{status}`** — {cell(desc) or '_(no description)_'}")
        lines.append("")
        content = resolved.get("content", {})
        media = content.get("application/json", {})
        schema = media.get("schema")
        if schema is not None:
            lines.append(f"Schema: {type_str(spec, schema)}")
            lines.append("")
        # Examples: prefer explicit examples, fall back to single example.
        examples = media.get("examples")
        if examples:
            first_key = next(iter(examples))
            ex = spec.resolve(examples[first_key])
            summary = ex.get("summary", first_key)
            lines.append(f"Example — {cell(summary)}:")
            lines.append("")
            lines.extend(_json_block(ex.get("value")))
        elif "example" in media:
            lines.extend(_json_block(media["example"]))
    return lines


def render_operation(spec: Spec, entry: dict[str, Any], anchors: Anchors) -> list[str]:
    op = entry["op"]
    heading = f"{entry['method']} `{entry['path']}`"
    anchors.register(heading)  # keep anchor counter in sync with the TOC
    lines = [f"### {heading}", ""]
    if op.get("summary"):
        lines.append(f"**{op['summary']}**")
        lines.append("")
    if op.get("operationId"):
        lines.append(f"Operation ID: {code(op['operationId'])}")
        lines.append("")
    if op.get("description"):
        lines.append(op["description"])
        lines.append("")

    # Security / scopes.
    security = op.get("security")
    if security:
        scopes: list[str] = []
        for req in security:
            for _scheme, sc in req.items():
                scopes.extend(sc)
        if scopes:
            uniq = ", ".join(code(s) for s in dict.fromkeys(scopes))
            lines.append(f"Requires authentication. Scope: {uniq}")
        else:
            lines.append("Requires authentication.")
        lines.append("")

    lines.append("**Parameters**")
    lines.append("")
    lines.extend(render_params_table(spec, merged_params(spec, entry)))
    lines.extend(render_request_body(spec, op))
    lines.extend(render_responses(spec, op))
    lines.append("---")
    lines.append("")
    return lines


def tag_filename(tag: str) -> str:
    return gh_slug(tag).strip("-") + ".md"


def render_tag_page(spec: Spec, tag: str, entries: list[dict[str, Any]]) -> str:
    anchors = Anchors()
    out: list[str] = [f"# {tag}", ""]
    out.append(f"{len(entries)} endpoint(s). [Back to index](README.md)")
    out.append("")

    # Table of contents for the tag.
    out.append("## Endpoints")
    out.append("")
    toc_anchors = Anchors()
    for entry in entries:
        heading = f"{entry['method']} `{entry['path']}`"
        anchor = toc_anchors.register(heading)
        summary = entry["op"].get("summary", "")
        label = f"{entry['method']} {entry['path']}"
        suffix = f" — {summary}" if summary else ""
        out.append(f"- [{label}](#{anchor}){suffix}")
    out.append("")

    for entry in entries:
        out.extend(render_operation(spec, entry, anchors))
    return "\n".join(out).rstrip() + "\n"


def render_models_page(spec: Spec) -> str:
    schemas = spec.doc.get("components", {}).get("schemas", {})
    out: list[str] = ["# Data Models", ""]
    out.append(
        "Schemas referenced by request and response bodies. "
        "[Back to index](README.md)"
    )
    out.append("")
    out.append("## Index")
    out.append("")
    for name in schemas:
        out.append(f"- [{name}](#{gh_slug(name)})")
    out.append("")

    for name, schema in schemas.items():
        out.append(f"## {name}")
        out.append("")
        if schema.get("description"):
            out.append(schema["description"])
            out.append("")
        out.extend(render_schema_body(spec, schema))
        out.append("---")
        out.append("")
    return "\n".join(out).rstrip() + "\n"


def render_index(spec: Spec, tag_order: list[str], by_tag: dict[str, list]) -> str:
    info = spec.doc.get("info", {})
    out: list[str] = [f"# {info.get('title', 'API')}", ""]
    if info.get("version"):
        out.append(f"**Version:** {info['version']}")
        out.append("")

    servers = spec.doc.get("servers", [])
    if servers:
        out.append("## Servers")
        out.append("")
        for s in servers:
            desc = f" — {s['description']}" if s.get("description") else ""
            out.append(f"- {code(s['url'])}{desc}")
        out.append("")

    if info.get("description"):
        out.append("## Overview")
        out.append("")
        out.append(info["description"])
        out.append("")

    total = sum(len(v) for v in by_tag.values())
    out.append("## Endpoints by category")
    out.append("")
    out.append(f"{total} endpoints across {len(tag_order)} categories.")
    out.append("")
    out.append("| Category | Endpoints | Documentation |")
    out.append("| --- | --- | --- |")
    for tag in tag_order:
        out.append(
            f"| {cell(tag)} | {len(by_tag[tag])} | [{tag_filename(tag)}]({tag_filename(tag)}) |"
        )
    out.append("")

    out.append("## Reference")
    out.append("")
    out.append("- [Data Models](models.md)")
    out.append("")
    out.append(
        "> Generated from `market.json` by `scripts/generate_docs.py`. "
        "Do not edit these files by hand — update the spec and regenerate."
    )
    out.append("")
    return "\n".join(out).rstrip() + "\n"


# --------------------------------------------------------------------------- #
# Entry point
# --------------------------------------------------------------------------- #

def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--spec", default="market.json", type=Path)
    parser.add_argument("--out", default="docs", type=Path)
    args = parser.parse_args()

    doc = json.loads(args.spec.read_text(encoding="utf-8"))
    spec = Spec(doc)
    tag_order, by_tag = collect_operations(spec)

    args.out.mkdir(parents=True, exist_ok=True)

    (args.out / "README.md").write_text(
        render_index(spec, tag_order, by_tag), encoding="utf-8"
    )
    (args.out / "models.md").write_text(render_models_page(spec), encoding="utf-8")

    for tag in tag_order:
        page = render_tag_page(spec, tag, by_tag[tag])
        (args.out / tag_filename(tag)).write_text(page, encoding="utf-8")

    print(f"Wrote {len(tag_order) + 2} files to {args.out}/")
    print(f"  index + models + {len(tag_order)} category pages")
    print(f"  {sum(len(v) for v in by_tag.values())} endpoints documented")


if __name__ == "__main__":
    main()
