# Copyright 2026 Ferrule contributors
# SPDX-License-Identifier: Apache-2.0
# Copied from https://github.com/shrijayan/ferrule/blob/ea62784146f05b4f15ccdf269f30f6fcf7b98c60/scripts/opencode/config_models.py
# Modified by The Ferrule Authors: Json is a TypeAlias, for Python 3.10; an ``Encoded`` schema
# with a decoded twin keeps its suffix; the resource tree follows the spec's operations.
"""Name every schema of the opencode spec as a model in its stainless.yml.

The opencode SDK exports each ``$defs`` entry of ``spec/contract.json`` from ``opencode.types``
under the name its own generator gave it (``Agent.Info`` -> ``AgentInfo``,
``Session.NotFoundErrorEncoded`` -> ``SessionNotFoundErrorBody``, ``session.created`` ->
``SessionCreatedEvent``). ``models:`` is how a stainless.yml keeps such names, so this script
writes one model per component schema, under ``$shared``, keyed by that name in snake case, and
the ``custom_casings`` that spell the keys back as the SDK does (``ConfigLSPServer``,
``MoneyUSD``). Both go between marker comments, so a new spec is applied by running it again.

The resource tree after the models follows the spec: an operation missing from it is added
where its tag and ``x-opencode-client-path`` put it (``experimental`` + ``["blob", "get"]`` ->
``experimental.blob.get``), a method whose endpoint moved gets the new one, and a method whose
endpoint is gone is removed. Methods already there keep their place and settings. A method of
an endpoint whose ``data`` the SDK returns (``x-opencode-unwrap-data``) gets
``unwrap_response: data``.

``apply`` is pure and deterministic; only ``main`` touches files. See ADR 0015.
"""

from __future__ import annotations

import re
import json
import argparse
from typing import Any, TypeAlias, cast
from pathlib import Path

Json: TypeAlias = dict[str, Any]

MODELS_BEGIN = "  # <ferrule:models> written by scripts/opencode/config_models.py"
MODELS_END = "  # </ferrule:models>"
CASINGS_BEGIN = "# <ferrule:casings> written by scripts/opencode/config_models.py"
CASINGS_END = "# </ferrule:casings>"
SCHEMAS_PREFIX = "#/components/schemas/"

# Words Stainless spells upper-case in class names unless custom_casings says otherwise
# (crates/converter/src/extensions/casings.rs DEFAULT_INITIALISMS).
DEFAULT_INITIALISMS = frozenset(
    {
        "3ds", "ach", "acl", "ai", "api", "ats", "cpu", "crm", "db", "dns", "e2e", "eeoc", "gb",
        "gpu", "hd", "hris", "html", "http", "https", "id", "ip", "iso", "jsonl", "kb", "kyb",
        "kyc", "lfs", "mb", "mp3", "mp4", "nft", "saml", "sdk", "sku", "sms", "ss", "ssh", "sso",
        "url",
    }
)  # fmt: skip

_WORD_SPLIT = re.compile(r"[^0-9A-Za-z]+")
_ACRONYM_BOUNDARY = re.compile(r"([A-Z]+)([A-Z][a-z])")
_CASE_BOUNDARY = re.compile(r"([a-z0-9])([A-Z])")
_NUMBERED = re.compile(r"^(.*)_(\d+)$")


class ModelsError(ValueError):
    """Raised when two schemas get one name, or the config has no place for the models."""


def pascal(name: str) -> str:
    """``session.message.user`` -> ``SessionMessageUser``, inner capitals kept."""
    return "".join(part[0].upper() + part[1:] for part in _WORD_SPLIT.split(name) if part)


def words(name: str) -> list[str]:
    """``ConfigLSPServer`` -> ``["Config", "LSP", "Server"]``, as the SDK splits names."""
    spaced = _CASE_BOUNDARY.sub(r"\1 \2", _ACRONYM_BOUNDARY.sub(r"\1 \2", name))
    return [w for w in _WORD_SPLIT.split(spaced.replace(" ", "_")) if w]


def python_name(key: str, schemas: frozenset[str] = frozenset()) -> str:
    """Return the class or alias name the SDK's generator gives the definition ``key``.

    ``X.IDEncoded`` keeps its suffix when ``X.ID`` is one of ``schemas`` too.
    """
    suffix = ""
    numbered = _NUMBERED.match(key)
    if numbered:
        key, suffix = numbered.group(1), numbered.group(2)
    if key == "V2Event":
        name = "Event"
    elif key.startswith("V2Event."):
        name = pascal(key.removeprefix("V2Event.")) + "Event"
    elif key[:1].islower():
        name = pascal(key) + "Event"
    else:
        name = key.removesuffix("Encoded")
        if key.endswith("Encoded") and name.endswith("Error"):
            name += "Body"
        elif name in schemas:
            name = key
        name = pascal(name)
    return name + suffix


def _ref_counts(node: object, counts: dict[str, int]) -> dict[str, int]:
    """Count the ``$ref`` to each component schema under ``node``."""
    if isinstance(node, dict):
        ref = cast("Json", node).get("$ref")
        if isinstance(ref, str) and ref.startswith(SCHEMAS_PREFIX):
            name = ref.removeprefix(SCHEMAS_PREFIX)
            counts[name] = counts.get(name, 0) + 1
        for value in cast("Json", node).values():
            _ref_counts(value, counts)
    elif isinstance(node, list):
        for value in cast("list[object]", node):
            _ref_counts(value, counts)
    return counts


def envelopes(spec: Json) -> set[str]:
    """Return the schemas used only as the response of an endpoint whose ``data`` is returned.

    Those are not part of the API once unwrapped, and their names are the ones the unwrapped
    types get (``GenerateTextResponse``), so they are no models.
    """
    as_envelope: dict[str, int] = {}
    for item in cast("Json", spec.get("paths", {})).values():
        for op in cast("Json", item).values():
            if isinstance(op, dict) and cast("Json", op).get("x-opencode-unwrap-data"):
                content = cast("Json", op).get("responses", {}).get("200", {}).get("content", {})
                schema = content.get("application/json", {}).get("schema", {})
                ref = schema.get("$ref", "")
                if ref.startswith(SCHEMAS_PREFIX):
                    name = ref.removeprefix(SCHEMAS_PREFIX)
                    as_envelope[name] = as_envelope.get(name, 0) + 1
    everywhere = _ref_counts(spec, {})
    return {name for name, n in as_envelope.items() if everywhere.get(name) == n}


def model_entries(spec: Json) -> list[tuple[str, str]]:
    """``(model key, schema name)`` for every component schema but the envelopes, by key."""
    schemas = cast("Json", spec.get("components", {})).get("schemas", {})
    skip = envelopes(spec)
    names = frozenset(cast("Json", schemas))
    entries: dict[str, str] = {}
    for schema in sorted(names):
        if schema in skip:
            continue
        key = "_".join(w.lower() for w in words(python_name(schema, names)))
        if key in entries:
            msg = f"{schema} and {entries[key]} are both named {key}"
            raise ModelsError(msg)
        entries[key] = schema
    return sorted(entries.items())


def default_spelling(word: str) -> str:
    """How Stainless spells ``word`` (lower case) in a class name without custom casings."""
    return word.upper() if word in DEFAULT_INITIALISMS else word[:1].upper() + word[1:]


def casings(spec: Json) -> dict[str, Json]:
    """Return the ``custom_casings`` spelling every model key as the SDK names its schema."""
    wanted: dict[str, str] = {}
    names = frozenset(cast("Json", spec.get("components", {})).get("schemas", {}))
    for _, schema in model_entries(spec):
        for word in words(python_name(schema, names)):
            low = word.lower()
            if wanted.setdefault(low, word) != word:
                msg = f"{low} is spelled both {wanted[low]} and {word}"
                raise ModelsError(msg)
    out: dict[str, Json] = {}
    for low, word in sorted(wanted.items()):
        if word == default_spelling(low):
            continue
        if word == low.upper():
            out[low] = {"initialism": True}
        elif word == low[:1].upper() + low[1:]:
            out[low] = {"initialism": False}
        else:
            out[low] = {"pascal": word}
    return out


def models_block(spec: Json) -> str:
    """Return the ``$shared`` resource with every model, between its markers."""
    lines = [MODELS_BEGIN, "  $shared:", "    models:"]
    lines += [f'      {key}: "{SCHEMAS_PREFIX}{schema}"' for key, schema in model_entries(spec)]
    return "\n".join([*lines, MODELS_END])


def casings_block(spec: Json) -> str:
    """Return the top-level ``custom_casings``, between its markers."""
    lines = [CASINGS_BEGIN, "custom_casings:"]
    for word, casing in casings(spec).items():
        (field, value), *_ = casing.items()
        lines.append(f"  {word}: {{ {field}: {json.dumps(value)} }}")
    return "\n".join([*lines, CASINGS_END])


def _replace(text: str, markers: tuple[str, str], block: str, anchor: str, *, after: bool) -> str:
    begin, end = markers
    if begin in text:
        head, rest = text.split(begin, 1)
        if end not in rest:
            msg = f"{begin.strip()} has no {end.strip()}"
            raise ModelsError(msg)
        return head + block + rest.split(end, 1)[1]
    if anchor not in text:
        msg = f"the config has no {anchor.strip()!r} line"
        raise ModelsError(msg)
    placed = anchor + block + "\n" if after else "\n" + block + anchor
    return text.replace(anchor, placed, 1)


_METHOD_LINE = re.compile(
    r"^(?P<indent> +)(?P<name>\w+): (?P<verb>get|post|put|patch|delete) (?P<path>\S+)$",
    re.MULTILINE,
)


def unwrapped(spec: Json) -> set[str]:
    """Return the ``verb path`` endpoints whose ``data`` the SDK returns."""
    found: set[str] = set()
    for path, item in cast("Json", spec.get("paths", {})).items():
        for verb, op in cast("Json", item).items():
            if isinstance(op, dict) and cast("Json", op).get("x-opencode-unwrap-data"):
                found.add(f"{verb} {path}")
    return found


def unwrap_methods(config: str, spec: Json) -> str:
    """Write each method of an unwrapped endpoint as ``{endpoint, unwrap_response: data}``."""
    wanted = unwrapped(spec)

    def rewrite(m: re.Match[str]) -> str:
        endpoint = f"{m['verb']} {m['path']}"
        if endpoint not in wanted or m["name"] == "endpoint":
            return m.group(0)
        pad = m["indent"] + "  "
        return f"{m['indent']}{m['name']}:\n{pad}endpoint: {endpoint}\n{pad}unwrap_response: data"

    return _METHOD_LINE.sub(rewrite, config)


_VERBS = ("get", "post", "put", "patch", "delete")
_CAMEL = re.compile(r"(?<=[a-z0-9])(?=[A-Z])")


def snake(name: str) -> str:
    """``persistentPty`` -> ``persistent_pty``."""
    return _CAMEL.sub("_", name).lower()


def _norm(name: str) -> str:
    """``request_`` names the client path ``request``, ``connect_token`` ``connectToken``."""
    return name.replace("_", "").lower()


def operations(spec: Json) -> list[tuple[str, list[str], str]]:
    """``(endpoint, resource path, method)`` of every operation, in the spec's order."""
    found: list[tuple[str, list[str], str]] = []
    for path, item in cast("Json", spec.get("paths", {})).items():
        for verb in _VERBS:
            op = cast("Json", item).get(verb)
            if not isinstance(op, dict):
                continue
            tags = cast("list[str]", cast("Json", op).get("tags", []))
            client_path = cast("list[str]", cast("Json", op).get("x-opencode-client-path", []))
            if len(tags) != 1 or not client_path:
                msg = f"{verb} {path} has no single tag and x-opencode-client-path"
                raise ModelsError(msg)
            resource = [snake(tags[0]), *(snake(part) for part in client_path[:-1])]
            found.append((f"{verb} {path}", resource, snake(client_path[-1])))
    return found


def parse_tree(lines: list[str]) -> Json:
    """Read the resource tree: nested mappings whose leaves are kept as written."""
    root: Json = {}
    stack: list[tuple[int, Json]] = [(-1, root)]
    for line in lines:
        if not line.strip():
            continue
        indent = len(line) - len(line.lstrip(" "))
        key, sep, value = line.strip().partition(":")
        if not sep or line.lstrip().startswith(("#", "-")):
            msg = f"cannot read the resources line {line!r}"
            raise ModelsError(msg)
        while stack[-1][0] >= indent:
            stack.pop()
        if value.strip():
            stack[-1][1][key] = value.strip()
        else:
            child: Json = {}
            stack[-1][1][key] = child
            stack.append((indent, child))
    return root


def emit_tree(tree: Json, indent: int) -> list[str]:
    """Write ``tree`` back in the layout ``parse_tree`` reads."""
    lines: list[str] = []
    for key, value in tree.items():
        if isinstance(value, dict):
            lines.append(f"{' ' * indent}{key}:")
            lines += emit_tree(cast("Json", value), indent + 2)
        else:
            lines.append(f"{' ' * indent}{key}: {value}")
    return lines


def _methods_of(tree: Json, prefix: list[str]) -> list[tuple[str, list[str], str, Json]]:
    """``(endpoint, resource path, method, owning methods map)`` of every configured method."""
    found: list[tuple[str, list[str], str, Json]] = []
    for name, node in tree.items():
        node = cast("Json", node)
        methods = cast("Json", node.get("methods", {}))
        for method, value in methods.items():
            endpoint = value if isinstance(value, str) else cast("Json", value).get("endpoint")
            if not isinstance(endpoint, str):
                msg = f"{'.'.join([*prefix, name, method])} has no endpoint"
                raise ModelsError(msg)
            found.append((endpoint, [*prefix, name], method, methods))
        found += _methods_of(cast("Json", node.get("subresources", {})), [*prefix, name])
    return found


def _resource(tree: Json, path: list[str]) -> Json:
    """The node at ``path``, matching existing names loosely, created if missing."""
    children, node = tree, cast("Json", {})
    for depth, name in enumerate(path):
        key = next((k for k in children if _norm(k) == _norm(name)), name)
        node = cast("Json", children.setdefault(key, {}))
        if depth < len(path) - 1:
            children = cast("Json", node.setdefault("subresources", {}))
    return node


def _set_methods(node: Json) -> Json:
    """``node``'s methods map, placed before its subresources as the config writes it."""
    if "methods" not in node:
        rest = dict(node)
        node.clear()
        node["methods"] = {}
        node.update(rest)
    return cast("Json", node["methods"])


def _prune(tree: Json) -> None:
    """Drop resources left with neither methods nor subresources."""
    for name in list(tree):
        node = cast("Json", tree[name])
        if "subresources" in node:
            _prune(cast("Json", node["subresources"]))
        for key in ("methods", "subresources"):
            if node.get(key) == {}:
                del node[key]
        if not node:
            del tree[name]


def sync_resources(tree: Json, spec: Json) -> Json:
    """``tree`` with every operation of ``spec`` configured and no method of a gone endpoint."""
    ops = operations(spec)
    wanted = {endpoint for endpoint, _, _ in ops}
    configured = _methods_of(tree, [])
    have = {endpoint for endpoint, *_ in configured}
    moved = {
        (tuple(map(_norm, resource)), _norm(method)): endpoint
        for endpoint, resource, method in ops
        if endpoint not in have
    }
    for endpoint, resource, method, methods in configured:
        if endpoint in wanted:
            continue
        new = moved.get((tuple(map(_norm, resource)), _norm(method)))
        value = methods[method]
        if new is None:
            del methods[method]
        elif isinstance(value, str):
            methods[method] = new
        else:
            cast("Json", value)["endpoint"] = new
        have.add(new or endpoint)
    for endpoint, resource, method in ops:
        if endpoint not in have:
            _set_methods(_resource(tree, resource))[method] = endpoint
    _prune(tree)
    return tree


def resources_block(config: str, spec: Json) -> str:
    """``config`` with the resource tree after the models synced to ``spec``."""
    head, sep, tail = config.partition(MODELS_END + "\n")
    if not sep:
        msg = f"the config has no {MODELS_END.strip()!r} line"
        raise ModelsError(msg)
    lines = tail.split("\n")
    end = next((i for i, line in enumerate(lines) if line and not line.startswith(" ")), len(lines))
    tree = sync_resources(parse_tree(lines[:end]), spec)
    rest = "\n".join(lines[end:])
    return head + sep + "\n".join([*emit_tree(tree, 2), rest])


def apply(config: str, spec: Json) -> str:
    """``config`` with its models, resources, casings and unwrapped methods rewritten for ``spec``."""
    models = models_block(spec)
    text = _replace(config, (MODELS_BEGIN, MODELS_END), models, "\nresources:\n", after=True)
    text = resources_block(text, spec)
    casing = casings_block(spec)
    text = _replace(text, (CASINGS_BEGIN, CASINGS_END), casing, "\nreadme:\n", after=False)
    return unwrap_methods(text, spec)


def main(argv: list[str] | None = None) -> int:
    """Rewrite the models and casings of a stainless.yml from an OpenAPI document."""
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0] if __doc__ else None)
    parser.add_argument("spec", type=Path)
    parser.add_argument("config", type=Path)
    args = parser.parse_args(argv)
    config = cast("Path", args.config)
    spec = json.loads(cast("Path", args.spec).read_text(encoding="utf-8"))
    config.write_text(apply(config.read_text(encoding="utf-8"), spec), encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
