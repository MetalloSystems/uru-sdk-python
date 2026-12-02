from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="SessionPolicy")


@_attrs_define
class SessionPolicy:
    """
    Attributes:
        idle_timeout_seconds (int | Unset): Seconds a browser may go without its person at work before its session
            ends, 300 to 86400. Background requests the page makes on its own do not count.
        max_session_seconds (int | Unset): Seconds after signing in that any session, a browser's or an AI client's,
            ends however active it is, 3600 to 2592000.
    """

    idle_timeout_seconds: int | Unset = UNSET
    max_session_seconds: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        idle_timeout_seconds = self.idle_timeout_seconds

        max_session_seconds = self.max_session_seconds

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if idle_timeout_seconds is not UNSET:
            field_dict["idle_timeout_seconds"] = idle_timeout_seconds
        if max_session_seconds is not UNSET:
            field_dict["max_session_seconds"] = max_session_seconds

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        idle_timeout_seconds = d.pop("idle_timeout_seconds", UNSET)

        max_session_seconds = d.pop("max_session_seconds", UNSET)

        session_policy = cls(
            idle_timeout_seconds=idle_timeout_seconds,
            max_session_seconds=max_session_seconds,
        )

        session_policy.additional_properties = d
        return session_policy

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
