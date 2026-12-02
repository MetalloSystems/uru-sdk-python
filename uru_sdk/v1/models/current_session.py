from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="CurrentSession")


@_attrs_define
class CurrentSession:
    """
    Attributes:
        ends_at (str | Unset): When the session ends however active it is, the maximum session length
            after it signed in. Null when the maximum is off.
        id (str | Unset): The session's id (UUID).
        idle_ends_at (str | Unset): When the session ends unless its browser reports activity first. Null
            when no idle timeout applies.
        idle_timeout_seconds (int | Unset): The idle timeout this browser session is held to, in seconds. Null when
            it is off, and for an AI client, which no idle timeout applies to.
        signed_in_at (str | Unset): When the session signed in.
    """

    ends_at: str | Unset = UNSET
    id: str | Unset = UNSET
    idle_ends_at: str | Unset = UNSET
    idle_timeout_seconds: int | Unset = UNSET
    signed_in_at: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        ends_at = self.ends_at

        id = self.id

        idle_ends_at = self.idle_ends_at

        idle_timeout_seconds = self.idle_timeout_seconds

        signed_in_at = self.signed_in_at

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if ends_at is not UNSET:
            field_dict["ends_at"] = ends_at
        if id is not UNSET:
            field_dict["id"] = id
        if idle_ends_at is not UNSET:
            field_dict["idle_ends_at"] = idle_ends_at
        if idle_timeout_seconds is not UNSET:
            field_dict["idle_timeout_seconds"] = idle_timeout_seconds
        if signed_in_at is not UNSET:
            field_dict["signed_in_at"] = signed_in_at

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        ends_at = d.pop("ends_at", UNSET)

        id = d.pop("id", UNSET)

        idle_ends_at = d.pop("idle_ends_at", UNSET)

        idle_timeout_seconds = d.pop("idle_timeout_seconds", UNSET)

        signed_in_at = d.pop("signed_in_at", UNSET)

        current_session = cls(
            ends_at=ends_at,
            id=id,
            idle_ends_at=idle_ends_at,
            idle_timeout_seconds=idle_timeout_seconds,
            signed_in_at=signed_in_at,
        )

        current_session.additional_properties = d
        return current_session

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
