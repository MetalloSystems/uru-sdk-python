from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="GuestExecRequest")


@_attrs_define
class GuestExecRequest:
    """
    Attributes:
        command (str): The program to run in the guest, with no shell: a path, or a name the guest finds through the
            account's PATH.
        args (list[str] | Unset): The arguments of the command, one entry each. The command itself is not repeated here.
        env (list[str] | Unset): The process's whole environment, each variable as NAME=value. Omitted gives it the
            account's own login environment.
        stdin (str | Unset): Text passed to the process as its standard input. It is not base64.
        timeout_seconds (int | Unset): How long the command may run, in seconds, 1 to 3600. Omitted means 60. The guest
            kills a command that runs longer, and every process it started.
    """

    command: str
    args: list[str] | Unset = UNSET
    env: list[str] | Unset = UNSET
    stdin: str | Unset = UNSET
    timeout_seconds: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        command = self.command

        args: list[str] | Unset = UNSET
        if not isinstance(self.args, Unset):
            args = self.args

        env: list[str] | Unset = UNSET
        if not isinstance(self.env, Unset):
            env = self.env

        stdin = self.stdin

        timeout_seconds = self.timeout_seconds

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "command": command,
            }
        )
        if args is not UNSET:
            field_dict["args"] = args
        if env is not UNSET:
            field_dict["env"] = env
        if stdin is not UNSET:
            field_dict["stdin"] = stdin
        if timeout_seconds is not UNSET:
            field_dict["timeout_seconds"] = timeout_seconds

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        command = d.pop("command")

        args = cast(list[str], d.pop("args", UNSET))

        env = cast(list[str], d.pop("env", UNSET))

        stdin = d.pop("stdin", UNSET)

        timeout_seconds = d.pop("timeout_seconds", UNSET)

        guest_exec_request = cls(
            command=command,
            args=args,
            env=env,
            stdin=stdin,
            timeout_seconds=timeout_seconds,
        )

        guest_exec_request.additional_properties = d
        return guest_exec_request

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> Any:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: Any) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
