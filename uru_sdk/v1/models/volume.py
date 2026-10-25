from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="Volume")


@_attrs_define
class Volume:
    """
    Attributes:
        allocated_bytes (int | Unset): The space the disk takes on the datastore, in bytes, its snapshots' layers
            included.
        disk_id (str | Unset): The UUID of the disk (the id of its VM disk entry). It names the disk in the volume
            endpoints and in a VM's volume_id.
        former_vm_exists (bool | Unset): True when the VM in former_vm_id still exists.
        former_vm_id (str | Unset): The UUID of the VM the disk was created for. Omitted when a VM uses the disk.
        size_bytes (int | Unset): The disk's size in bytes.
        snapshots (int | Unset): How many snapshots the disk has.
        vm_id (str | Unset): The UUID of the VM that uses the disk. Omitted when no VM does.
    """

    allocated_bytes: int | Unset = UNSET
    disk_id: str | Unset = UNSET
    former_vm_exists: bool | Unset = UNSET
    former_vm_id: str | Unset = UNSET
    size_bytes: int | Unset = UNSET
    snapshots: int | Unset = UNSET
    vm_id: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        allocated_bytes = self.allocated_bytes

        disk_id = self.disk_id

        former_vm_exists = self.former_vm_exists

        former_vm_id = self.former_vm_id

        size_bytes = self.size_bytes

        snapshots = self.snapshots

        vm_id = self.vm_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if allocated_bytes is not UNSET:
            field_dict["allocated_bytes"] = allocated_bytes
        if disk_id is not UNSET:
            field_dict["disk_id"] = disk_id
        if former_vm_exists is not UNSET:
            field_dict["former_vm_exists"] = former_vm_exists
        if former_vm_id is not UNSET:
            field_dict["former_vm_id"] = former_vm_id
        if size_bytes is not UNSET:
            field_dict["size_bytes"] = size_bytes
        if snapshots is not UNSET:
            field_dict["snapshots"] = snapshots
        if vm_id is not UNSET:
            field_dict["vm_id"] = vm_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        allocated_bytes = d.pop("allocated_bytes", UNSET)

        disk_id = d.pop("disk_id", UNSET)

        former_vm_exists = d.pop("former_vm_exists", UNSET)

        former_vm_id = d.pop("former_vm_id", UNSET)

        size_bytes = d.pop("size_bytes", UNSET)

        snapshots = d.pop("snapshots", UNSET)

        vm_id = d.pop("vm_id", UNSET)

        volume = cls(
            allocated_bytes=allocated_bytes,
            disk_id=disk_id,
            former_vm_exists=former_vm_exists,
            former_vm_id=former_vm_id,
            size_bytes=size_bytes,
            snapshots=snapshots,
            vm_id=vm_id,
        )

        volume.additional_properties = d
        return volume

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
