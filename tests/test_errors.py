import pytest

from uru_sdk import errors


@pytest.mark.parametrize(
    ("status", "cls"),
    [
        (401, errors.UnauthorizedError),
        (402, errors.UnlicensedError),
        (403, errors.ForbiddenError),
        (404, errors.NotFoundError),
        (409, errors.ConflictError),
        (422, errors.InvalidError),
        (423, errors.LockedError),
        (400, errors.UruError),
        (500, errors.UruError),
        (502, errors.UruError),
    ],
)
def test_error_for_picks_the_class_of_the_status(status, cls):
    err = errors.error_for(status, b'{"error": "nope"}')
    assert type(err) is cls
    assert err.status == status
    assert err.message == "nope"
    assert str(err) == "nope"


def test_every_class_is_a_uru_error():
    for cls in (
        errors.UnauthorizedError,
        errors.UnlicensedError,
        errors.ForbiddenError,
        errors.NotFoundError,
        errors.ConflictError,
        errors.InvalidError,
        errors.LockedError,
        errors.TaskFailedError,
    ):
        assert issubclass(cls, errors.UruError)


def test_error_for_keeps_the_body():
    err = errors.error_for(404, b'{"error": "no such vm"}')
    assert err.body == b'{"error": "no such vm"}'


def test_error_for_a_body_that_is_not_the_envelope_falls_back_to_the_status():
    err = errors.error_for(502, b"<html>bad gateway</html>")
    assert err.message == "HTTP 502"
    assert err.body == b"<html>bad gateway</html>"


def test_error_for_json_without_an_error_field_falls_back_to_the_status():
    assert errors.error_for(500, b'{"data": 1}').message == "HTTP 500"
    assert errors.error_for(500, b"[1]").message == "HTTP 500"
    assert errors.error_for(500, b'{"error": 7}').message == "HTTP 500"


def test_task_failed_carries_the_task_and_its_message():
    task = object()
    err = errors.TaskFailedError(task, "disk full")
    assert err.task is task
    assert err.status is None
    assert str(err) == "disk full"
