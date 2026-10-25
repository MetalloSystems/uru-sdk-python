from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="GuestFileSystem")


@_attrs_define
class GuestFileSystem:
    r"""
    Attributes:
        available_bytes (int | Unset): What an ordinary user can still write, less than size less used where the file
            system keeps a reserve.
        mount (str | Unset): Where it is mounted, as /var, or its drive, as C:\.
        size_bytes (int | Unset): Its size, in bytes.
        type_ (str | Unset): The file system's type as the guest names it: ext4, xfs, btrfs, NTFS, ReFS.
        used_bytes (int | Unset): What it holds, in bytes.
    """

    available_bytes: int | Unset = UNSET
    mount: str | Unset = UNSET
    size_bytes: int | Unset = UNSET
    type_: str | Unset = UNSET
    used_bytes: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        available_bytes = self.available_bytes

        mount = self.mount

        size_bytes = self.size_bytes

        type_ = self.type_

        used_bytes = self.used_bytes

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if available_bytes is not UNSET:
            field_dict["available_bytes"] = available_bytes
        if mount is not UNSET:
            field_dict["mount"] = mount
        if size_bytes is not UNSET:
            field_dict["size_bytes"] = size_bytes
        if type_ is not UNSET:
            field_dict["type"] = type_
        if used_bytes is not UNSET:
            field_dict["used_bytes"] = used_bytes

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        available_bytes = d.pop("available_bytes", UNSET)

        mount = d.pop("mount", UNSET)

        size_bytes = d.pop("size_bytes", UNSET)

        type_ = d.pop("type", UNSET)

        used_bytes = d.pop("used_bytes", UNSET)

        guest_file_system = cls(
            available_bytes=available_bytes,
            mount=mount,
            size_bytes=size_bytes,
            type_=type_,
            used_bytes=used_bytes,
        )

        guest_file_system.additional_properties = d
        return guest_file_system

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
