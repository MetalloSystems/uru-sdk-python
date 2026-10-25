#!/bin/sh
# Runs the unit tests of the hand-written layer against the generated client.
#
#   scripts/test.sh
#
# Needs docker.
set -eu

root=$(cd "$(dirname "$0")/.." && pwd)
. "$root/scripts/pins.sh"

run -v "$root:/repo:ro" "$python_image" sh -c '
	cp -r /repo /tmp/build &&
	cd /tmp/build &&
	python -m venv /tmp/venv &&
	/tmp/venv/bin/pip install --quiet ".[test]" &&
	/tmp/venv/bin/python -m pytest -q -p no:cacheprovider tests'
