from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="PoolDisk")


@_attrs_define
class PoolDisk:
    """
    Attributes:
        device_id (str | Unset): The disk's stable hardware id (a WWID or serial): for a missing disk, the only name
            left for it.
        id (str | Unset): The node's id for the disk within the datastore.
        missing (bool | Unset): True when the node no longer sees the disk.
        path (str | Unset): The disk's device, [unknown] for one the datastore has lost.
        size_bytes (int | Unset): The disk's size in bytes.
    """

    device_id: str | Unset = UNSET
    id: str | Unset = UNSET
    missing: bool | Unset = UNSET
    path: str | Unset = UNSET
    size_bytes: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        device_id = self.device_id

        id = self.id

        missing = self.missing

        path = self.path

        size_bytes = self.size_bytes

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if device_id is not UNSET:
            field_dict["device_id"] = device_id
        if id is not UNSET:
            field_dict["id"] = id
        if missing is not UNSET:
            field_dict["missing"] = missing
        if path is not UNSET:
            field_dict["path"] = path
        if size_bytes is not UNSET:
            field_dict["size_bytes"] = size_bytes

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        device_id = d.pop("device_id", UNSET)

        id = d.pop("id", UNSET)

        missing = d.pop("missing", UNSET)

        path = d.pop("path", UNSET)

        size_bytes = d.pop("size_bytes", UNSET)

        pool_disk = cls(
            device_id=device_id,
            id=id,
            missing=missing,
            path=path,
            size_bytes=size_bytes,
        )

        pool_disk.additional_properties = d
        return pool_disk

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
