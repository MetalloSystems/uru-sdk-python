from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="ReplaceDatastoreDiskRequest")


@_attrs_define
class ReplaceDatastoreDiskRequest:
    """
    Attributes:
        device (str): The replacement, by the stable path the node's disk list gives it.
        disk_id (str): The disk to replace, lost or present, as the datastore's stats name it (disks[].id).
        wipe_devices (list[str] | Unset): Names device when it holds data that may be erased.
    """

    device: str
    disk_id: str
    wipe_devices: list[str] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        device = self.device

        disk_id = self.disk_id

        wipe_devices: list[str] | Unset = UNSET
        if not isinstance(self.wipe_devices, Unset):
            wipe_devices = self.wipe_devices

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "device": device,
                "disk_id": disk_id,
            }
        )
        if wipe_devices is not UNSET:
            field_dict["wipe_devices"] = wipe_devices

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        device = d.pop("device")

        disk_id = d.pop("disk_id")

        wipe_devices = cast(list[str], d.pop("wipe_devices", UNSET))

        replace_datastore_disk_request = cls(
            device=device,
            disk_id=disk_id,
            wipe_devices=wipe_devices,
        )

        replace_datastore_disk_request.additional_properties = d
        return replace_datastore_disk_request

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
