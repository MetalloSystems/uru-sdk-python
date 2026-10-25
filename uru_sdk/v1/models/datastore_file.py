from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="DatastoreFile")


@_attrs_define
class DatastoreFile:
    """
    Attributes:
        is_dir (bool | Unset): True for a directory.
        modified_at (str | Unset): When the entry was last changed, as an RFC 3339 timestamp.
        name (str | Unset): The entry's name in the listed directory, not its full path.
        size (int | Unset): The file's size in bytes.
    """

    is_dir: bool | Unset = UNSET
    modified_at: str | Unset = UNSET
    name: str | Unset = UNSET
    size: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        is_dir = self.is_dir

        modified_at = self.modified_at

        name = self.name

        size = self.size

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if is_dir is not UNSET:
            field_dict["is_dir"] = is_dir
        if modified_at is not UNSET:
            field_dict["modified_at"] = modified_at
        if name is not UNSET:
            field_dict["name"] = name
        if size is not UNSET:
            field_dict["size"] = size

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        is_dir = d.pop("is_dir", UNSET)

        modified_at = d.pop("modified_at", UNSET)

        name = d.pop("name", UNSET)

        size = d.pop("size", UNSET)

        datastore_file = cls(
            is_dir=is_dir,
            modified_at=modified_at,
            name=name,
            size=size,
        )

        datastore_file.additional_properties = d
        return datastore_file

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
