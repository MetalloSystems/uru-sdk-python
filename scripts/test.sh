#!/bin/sh
# Runs the unit tests of the hand-written layer against the generated client, on
# the newest Python the SDK is built with (default) or on the oldest it supports.
#
#   scripts/test.sh [3.15|3.11]
#
# Needs docker.
set -eu

root=$(cd "$(dirname "$0")/.." && pwd)
. "$root/scripts/pins.sh"
case ${1:-3.15} in
3.15) image=$python_image ;;
3.11) image=$python311_image ;;
*) echo "usage: $0 [3.15|3.11]" >&2; exit 2 ;;
esac

run -v "$root:/repo:ro" "$image" sh -c '
	cp -r /repo /tmp/build &&
	cd /tmp/build &&
	python -m venv /tmp/venv &&
	/tmp/venv/bin/pip install --quiet ".[test]" &&
	/tmp/venv/bin/python -m pytest -q -p no:cacheprovider tests'
