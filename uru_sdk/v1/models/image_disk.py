from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="ImageDisk")


@_attrs_define
class ImageDisk:
    """
    Attributes:
        file_size (int | Unset): What its file takes on the datastore, in bytes.
        index (int | Unset): Its place among the image's disks, from 0: what a VM disk's image_disk
            names.
        name (str | Unset): The disk's name in an OVA, empty for an image of one uploaded disk.
        size_gb (int | Unset): VirtualSize rounded up to whole GiB: the smallest size_gb a VM disk
            copied from it takes.
        virtual_size (int | Unset): The size the guest sees, in bytes.
    """

    file_size: int | Unset = UNSET
    index: int | Unset = UNSET
    name: str | Unset = UNSET
    size_gb: int | Unset = UNSET
    virtual_size: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        file_size = self.file_size

        index = self.index

        name = self.name

        size_gb = self.size_gb

        virtual_size = self.virtual_size

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if file_size is not UNSET:
            field_dict["file_size"] = file_size
        if index is not UNSET:
            field_dict["index"] = index
        if name is not UNSET:
            field_dict["name"] = name
        if size_gb is not UNSET:
            field_dict["size_gb"] = size_gb
        if virtual_size is not UNSET:
            field_dict["virtual_size"] = virtual_size

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        file_size = d.pop("file_size", UNSET)

        index = d.pop("index", UNSET)

        name = d.pop("name", UNSET)

        size_gb = d.pop("size_gb", UNSET)

        virtual_size = d.pop("virtual_size", UNSET)

        image_disk = cls(
            file_size=file_size,
            index=index,
            name=name,
            size_gb=size_gb,
            virtual_size=virtual_size,
        )

        image_disk.additional_properties = d
        return image_disk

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
