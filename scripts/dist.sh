#!/bin/sh
# Builds the sdist and wheel of <src-dir> (default: this checkout) into <out-dir>.
#
#   scripts/dist.sh <out-dir> [<src-dir>]
#
# Needs docker.
set -eu

[ $# -ge 1 ] && [ $# -le 2 ] || { echo "usage: $0 <out-dir> [<src-dir>]" >&2; exit 2; }
root=$(cd "$(dirname "$0")/.." && pwd)
. "$root/scripts/pins.sh"
src=$(cd "${2:-$root}" && pwd)
mkdir -p "$1"
out=$(cd "$1" && pwd)

run -v "$src:/repo:ro" -v "$out:/out" "$python_image" sh -c "
	cp -r /repo /tmp/src &&
	python -m venv /tmp/venv &&
	/tmp/venv/bin/pip install --quiet build==$build &&
	/tmp/venv/bin/python -m build --outdir /out /tmp/src"
