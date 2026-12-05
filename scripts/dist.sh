#!/bin/sh
# Builds the sdist and wheel of the checked-out tree into <out-dir>.
#
#   scripts/dist.sh <out-dir>
#
# Needs docker.
set -eu

[ $# -eq 1 ] || { echo "usage: $0 <out-dir>" >&2; exit 2; }
root=$(cd "$(dirname "$0")/.." && pwd)
. "$root/scripts/pins.sh"
mkdir -p "$1"
out=$(cd "$1" && pwd)

run -v "$root:/repo:ro" -v "$out:/out" "$python_image" sh -c "
	cp -r /repo /tmp/src &&
	python -m venv /tmp/venv &&
	/tmp/venv/bin/pip install --quiet build==$build &&
	/tmp/venv/bin/python -m build --outdir /out /tmp/src"
