"""Puts "Deprecated." at the start of the description of every deprecated operation and property in an OpenAPI spec.

openapi-python-client reads `deprecated` but never gives it to its templates, so this is how the generated
docstrings, and scripts/templates/python/endpoint_module.py.jinja's warning, learn of it.

    python mark_deprecations.py <spec> <marked-spec>
"""

import json
import sys

MARKER = "Deprecated."


def _mark(node: dict) -> None:
    description = node.get("description", "")
    if not description.startswith(MARKER):
        node["description"] = f"{MARKER} {description}".rstrip()


def _walk(node) -> None:
    if isinstance(node, dict):
        if node.get("deprecated") is True:
            _mark(node)
        for child in node.values():
            _walk(child)
    elif isinstance(node, list):
        for child in node:
            _walk(child)


def mark(spec: dict) -> dict:
    """The spec with every deprecated operation, property and parameter marked."""
    _walk(spec)
    return spec


def main(argv: list[str]) -> None:
    with open(argv[1]) as f:
        spec = json.load(f)
    with open(argv[2], "w") as f:
        json.dump(mark(spec), f, indent=2)


if __name__ == "__main__":
    main(sys.argv)
