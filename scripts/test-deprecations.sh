#!/bin/sh
# Proves, from two small fixture specs (tests/fixtures), that a deprecated operation
# and property are flagged in the generated client, that the CHANGELOG entry lists
# them and what else changed, and that the previous release is found right.
#
#   scripts/test-deprecations.sh
#
# Needs docker.
set -eu

root=$(cd "$(dirname "$0")/.." && pwd)
. "$root/scripts/pins.sh"
fail() { echo "FAIL: $*" >&2; exit 1; }
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT

# The previous release of a version: release candidates sort below their final
# release, and by number.
(
	cd "$tmp"
	git init -q
	git -c commit.gpgsign=false -c user.name=test -c user.email=test@example.com commit -q --allow-empty -m test
	for v in 0.5.0 0.6.0-rc.2 0.6.0-rc.10 0.6.0-rc.1; do git -c tag.gpgsign=false tag "v$v"; done
)
previous() {
	got=$(cd "$tmp" && "$root/scripts/previous-version.sh" "$1")
	[ "$got" = "$2" ] || fail "the release before $1 is '$got', want '$2'"
}
previous 0.6.0 0.6.0-rc.10
previous 0.6.0-rc.10 0.6.0-rc.2
previous 0.6.0-rc.2 0.6.0-rc.1
previous 0.6.0-rc.1 0.5.0
previous 0.5.0 ""
previous 0.7.0 0.6.0-rc.10

# The CHANGELOG entry.
fixtures=$root/tests/fixtures
entry=$("$root/scripts/changelog.sh" 0.6.0 "$fixtures/spec-new.json" 0.5.0 "$fixtures/spec-old.json")
has() { printf '%s\n' "$entry" | grep -Fqx -- "$1" || fail "the entry lacks the line: $1"; }
has "## 0.6.0"
has "Built from the Uru 0.6 release line."
has "Supports: Uru 0.6.x."
has "### Deprecations"
has '- `GET /things`: endpoint deprecated'
has '- `GET /things`: response property `data/legacy` deprecated'
has "### API changes since 0.5.0"
has "#### GET /widgets"
has "- endpoint added"
printf '%s\n' "$entry" | grep -Fq "Info" && fail "the entry has oasdiff's Info footer"
same=$("$root/scripts/changelog.sh" 0.6.1 "$fixtures/spec-new.json" 0.6.0 "$fixtures/spec-new.json")
printf '%s\n' "$same" | grep -Fqx "No API changes." || fail "the same spec twice should say: No API changes."
printf '%s\n' "$same" | grep -Fq "### Deprecations" && fail "the same spec twice has Deprecations"
first=$("$root/scripts/changelog.sh" 0.6.0 "$fixtures/spec-new.json")
printf '%s\n' "$first" | grep -Fqx "First release of this SDK." || fail "the first release should say so"
major=$("$root/scripts/changelog.sh" 2.1.0 "$fixtures/spec-new.json")
printf '%s\n' "$major" | grep -Fqx "Supports: Uru 2.x and 1.x." || fail "from Uru 2 an SDK supports N and N-1"

# The generated client.
"$root/scripts/generate.sh" "$fixtures/spec-new.json" "$tmp/out"
run -v "$tmp/out:/gen:ro" "$python_image" sh -c '
	pip install --quiet httpx attrs &&
	PYTHONPATH=/gen python - <<PY
import warnings

import httpx
from uru_sdk.v1 import AuthenticatedClient
from uru_sdk.v1.api.things import get_thing, list_things
from uru_sdk.v1.models.thing import Thing

assert "Deprecated." in list_things.sync_detailed.__doc__, "the deprecated operation is not flagged in its docstring"
assert "Deprecated." not in get_thing.sync_detailed.__doc__, "an operation that is not deprecated is flagged"
assert "legacy (str | Unset): Deprecated. The old name." in Thing.__doc__, "the deprecated property is not flagged"

client = AuthenticatedClient(base_url="http://127.0.0.1:1", token="t")

def warnings_of(call):
    with warnings.catch_warnings(record=True) as caught:
        warnings.simplefilter("always")
        try:
            call()
        except httpx.ConnectError:
            pass
    return [str(w.message) for w in caught if issubclass(w.category, DeprecationWarning)]

assert warnings_of(lambda: list_things.sync_detailed(client=client)) == [
    "GET /things is deprecated and will be removed from the API"
], "the deprecated operation does not warn"
assert warnings_of(lambda: get_thing.sync_detailed("1", client=client)) == [], "an operation that is not deprecated warns"
print("DEPRECATIONS_OK")
PY'
