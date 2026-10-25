#!/bin/sh
# Regenerates uru_sdk/v1, the generated client, in place from an OpenAPI spec.
#
#   scripts/generate.sh <spec-path> [<out-dir>]
#
# With <out-dir> the client is written to <out-dir>/uru_sdk/v1 instead, which the
# tests use. The generator's own pyproject.toml is kept in build/ for
# scripts/validate.sh, which checks that ours asks for what it needs.
#
# openapi-python-client never tells its templates that an operation or property is
# deprecated, so a copy of the spec (never the committed one) first gets
# "Deprecated." at the start of each such description, which the generated
# docstrings show and scripts/templates/python/endpoint_module.py.jinja turns into
# a DeprecationWarning. Needs docker.
set -eu

[ $# -ge 1 ] && [ $# -le 2 ] || { echo "usage: $0 <spec-path> [<out-dir>]" >&2; exit 2; }
root=$(cd "$(dirname "$0")/.." && pwd)
. "$root/scripts/pins.sh"
spec=$(cd "$(dirname "$1")" && pwd)/$(basename "$1")
check_version "$(cat "$root/spec/VERSION")"
out=$root
if [ $# -eq 2 ]; then
	mkdir -p "$2"
	out=$(cd "$2" && pwd)
fi

# A directory of its own, so two runs in one checkout never share files.
mkdir -p "$root/build"
gen=$(mktemp -d "$root/build/generated.XXXXXX")
trap 'rm -rf "$gen"' EXIT
run -v "$spec:/spec/openapi.json:ro" \
	-v "$root/scripts:/scripts:ro" \
	-v "$gen:/out" \
	"$python_image" python /scripts/mark_deprecations.py /spec/openapi.json /out/openapi.json
run -v "$gen/openapi.json:/spec/openapi.json:ro" \
	-v "$root/scripts/openapi-python-client.yaml:/config.yaml:ro" \
	-v "$root/scripts/templates/python:/templates:ro" \
	-v "$gen:/out" \
	"$python_image" sh -c '
		python -m venv /tmp/venv &&
		/tmp/venv/bin/pip install --quiet openapi-python-client==$1 ruff==$2 &&
		PATH=/tmp/venv/bin:$PATH openapi-python-client generate \
			--path /spec/openapi.json --config /config.yaml --custom-template-path /templates \
			--output-path /out/pkg --meta uv' sh "$openapi_python_client" "$ruff"

# The generator cannot name a dotted package and its imports are relative, so it
# writes package "v1", which moves under uru_sdk/.
mkdir -p "$out/uru_sdk"
rm -rf "$out/uru_sdk/v1"
mv "$gen/pkg/v1" "$out/uru_sdk/v1"
cp "$gen/pkg/pyproject.toml" "$root/build/generator-pyproject.toml"
