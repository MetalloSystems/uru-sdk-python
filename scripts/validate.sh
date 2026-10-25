#!/bin/sh
# Checks the tree: it installs and imports, the generated client sits in the v1
# namespace, and pyproject.toml lists every dependency the generator's own
# pyproject.toml asks for (scripts/generate.sh keeps that one in build/).
#
#   scripts/validate.sh
#
# Needs docker.
set -eu

root=$(cd "$(dirname "$0")/.." && pwd)
. "$root/scripts/pins.sh"
[ -f "$root/build/generator-pyproject.toml" ] || { echo "run scripts/generate.sh first" >&2; exit 2; }

run -v "$root:/repo:ro" "$python_image" sh -c '
	python - <<PY
import re, tomllib

def names(path):
    with open(path, "rb") as f:
        deps = tomllib.load(f)["project"].get("dependencies", [])
    return {re.split(r"[<>=!~ ;\[]", d, 1)[0].lower().replace("_", "-") for d in deps}

missing = names("/repo/build/generator-pyproject.toml") - names("/repo/pyproject.toml")
if missing:
    raise SystemExit("pyproject.toml lacks what the generator needs: " + ", ".join(sorted(missing)))
PY
	cp -r /repo /tmp/build &&
	pip install --quiet /tmp/build &&
	python -c "from uru_sdk.v1 import AuthenticatedClient, Client; from uru_sdk import connect, errors; print(\"PY_SDK_OK\")"'
