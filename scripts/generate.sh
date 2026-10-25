#!/bin/sh
# Regenerates uru_sdk/v1, the generated client, in place from an OpenAPI spec.
#
#   scripts/generate.sh <spec-path>
#
# The generator's own pyproject.toml is kept in build/ for scripts/validate.sh,
# which checks that ours lists what it needs. Needs docker.
set -eu

[ $# -eq 1 ] || { echo "usage: $0 <spec-path>" >&2; exit 2; }
root=$(cd "$(dirname "$0")/.." && pwd)
. "$root/scripts/pins.sh"
spec=$(cd "$(dirname "$1")" && pwd)/$(basename "$1")
check_version "$(cat "$root/spec/VERSION")"

gen=$root/build/generated
rm -rf "$gen"
mkdir -p "$gen"
run -v "$spec:/spec/openapi.json:ro" \
	-v "$root/scripts/openapi-python-client.yaml:/config.yaml:ro" \
	-v "$gen:/out" \
	"$python_image" sh -c '
		python -m venv /tmp/venv &&
		/tmp/venv/bin/pip install --quiet openapi-python-client==$1 ruff==$2 &&
		PATH=/tmp/venv/bin:$PATH openapi-python-client generate \
			--path /spec/openapi.json --config /config.yaml \
			--output-path /out/pkg --meta uv' sh "$openapi_python_client" "$ruff"

# The generator cannot name a dotted package and its imports are relative, so it
# writes package "v1", which moves under uru_sdk/.
rm -rf "$root/uru_sdk/v1"
mv "$gen/pkg/v1" "$root/uru_sdk/v1"
cp "$gen/pkg/pyproject.toml" "$root/build/generator-pyproject.toml"
rm -rf "$gen"
