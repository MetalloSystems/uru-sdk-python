from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="GuestMemoryType0")


@_attrs_define
class GuestMemoryType0:
    """The guest's memory, as the tools last reported it. Null when they never did.

    Attributes:
        available_bytes (int | Unset): What it could hand out without swapping, cache it would drop included.
        total_bytes (int | Unset): The memory the guest's kernel manages.
    """

    available_bytes: int | Unset = UNSET
    total_bytes: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        available_bytes = self.available_bytes

        total_bytes = self.total_bytes

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if available_bytes is not UNSET:
            field_dict["available_bytes"] = available_bytes
        if total_bytes is not UNSET:
            field_dict["total_bytes"] = total_bytes

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        available_bytes = d.pop("available_bytes", UNSET)

        total_bytes = d.pop("total_bytes", UNSET)

        guest_memory_type_0 = cls(
            available_bytes=available_bytes,
            total_bytes=total_bytes,
        )

        guest_memory_type_0.additional_properties = d
        return guest_memory_type_0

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
