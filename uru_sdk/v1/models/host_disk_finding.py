from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="HostDiskFinding")


@_attrs_define
class HostDiskFinding:
    """
    Attributes:
        detail (str | Unset): The specifics: a filesystem and its label, a mountpoint, a VM, a volume group.
        device (str | Unset): The disk, or the partition the finding is on.
        kind (str | Unset): What was found. These make a disk in_use: mounted, swap_active, holder (another device is
            built on it), vg_member, attached_to_vm, busy (held open), system_disk, read_only, removable, san_lun,
            no_stable_path, too_small. These make it has_data: partition_table, partition, signature (a filesystem, RAID
            member or other format), orphan_pv. A kind this version does not know is unknown, and makes the disk in_use.
        size_bytes (int | Unset): A partition's size.
    """

    detail: str | Unset = UNSET
    device: str | Unset = UNSET
    kind: str | Unset = UNSET
    size_bytes: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        detail = self.detail

        device = self.device

        kind = self.kind

        size_bytes = self.size_bytes

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if detail is not UNSET:
            field_dict["detail"] = detail
        if device is not UNSET:
            field_dict["device"] = device
        if kind is not UNSET:
            field_dict["kind"] = kind
        if size_bytes is not UNSET:
            field_dict["size_bytes"] = size_bytes

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        detail = d.pop("detail", UNSET)

        device = d.pop("device", UNSET)

        kind = d.pop("kind", UNSET)

        size_bytes = d.pop("size_bytes", UNSET)

        host_disk_finding = cls(
            detail=detail,
            device=device,
            kind=kind,
            size_bytes=size_bytes,
        )

        host_disk_finding.additional_properties = d
        return host_disk_finding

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
