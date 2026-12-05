# Sourced by the other scripts. Everything that fixes what a regenerated tree
# looks like lives here, because the drift check and a release only agree while
# the tools are the same. Every image is an exact tag plus its digest, so a tag
# moved upstream cannot change the output. Moving a pin means regenerating and
# reviewing the diff of what it produces.
python_image=python:3.15.1-slim@sha256:533b0b2f9b5d46fd097091cf826f27902f1d6c3bca714b6dc74551356aa97a51
# Writes the changelog of an SDK release from two specs.
oasdiff_image=tufin/oasdiff:v1.33.0@sha256:6263a96dd2ef0726c54e21fea9b8e1607eac4841add0079324b424c1f52b819c

# The oldest Python the SDK supports (requires-python), for the tests.
python311_image=python:3.11.17-slim@sha256:b7a9e5f6a93d6d4a31f129bbd4bdee69efccb6ded0fb230d78aafaf37af98377
openapi_python_client=0.29.0
ruff=0.17.2
build=1.6.1

# An SDK version is a Uru release version: MAJOR.MINOR.PATCH, or a release
# candidate MAJOR.MINOR.PATCH-rc.N.
check_version() {
	printf '%s\n' "$1" | grep -Eq '^[0-9]+\.[0-9]+\.[0-9]+(-rc\.[0-9]+)?$' || {
		echo "version must be MAJOR.MINOR.PATCH or MAJOR.MINOR.PATCH-rc.N, got: $1" >&2
		exit 2
	}
}

# The containers run as the caller with HOME=/tmp, as a CI runner service may
# export no HOME.
run() {
	docker run --rm --user "$(id -u):$(id -g)" -e HOME=/tmp "$@"
}
