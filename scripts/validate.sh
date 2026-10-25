#!/bin/sh
# Checks the tree: it installs and imports, the generated client sits in the v1
# namespace, and pyproject.toml asks for every dependency the generator's own
# pyproject.toml asks for, with the same constraint (scripts/generate.sh keeps
# that one in build/).
#
#   scripts/validate.sh
#
# Needs docker.
set -eu

root=$(cd "$(dirname "$0")/.." && pwd)
. "$root/scripts/pins.sh"
[ -f "$root/build/generator-pyproject.toml" ] || { echo "run scripts/generate.sh first" >&2; exit 2; }

# Each step is part of one && chain, so the first failure fails the script.
run -v "$root:/repo:ro" "$python_image" sh -c '
	python - <<PY &&
import re, tomllib

def requirements(path):
    with open(path, "rb") as f:
        project = tomllib.load(f)["project"]
    found = {"python": project["requires-python"].replace(" ", "")}
    for dep in project.get("dependencies", []):
        name = re.split(r"[<>=!~ ;\[]", dep, maxsplit=1)[0]
        found[name.lower().replace("_", "-")] = dep[len(name):].replace(" ", "")
    return found

generator = requirements("/repo/build/generator-pyproject.toml")
ours = requirements("/repo/pyproject.toml")
problems = [
    f"{name}: the generator needs {spec!r}, pyproject.toml has {ours.get(name)!r}"
    for name, spec in sorted(generator.items())
    if ours.get(name) != spec
]
if problems:
    raise SystemExit("pyproject.toml differs from what the generator needs:\n  " + "\n  ".join(problems))
PY
	cp -r /repo /tmp/build &&
	pip install --quiet /tmp/build &&
	python -c "from uru_sdk.v1 import AuthenticatedClient, Client; from uru_sdk import connect, errors; print(\"PY_SDK_OK\")"'
