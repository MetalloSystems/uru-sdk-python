from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="AddDatastoreDisksRequest")


@_attrs_define
class AddDatastoreDisksRequest:
    """
    Attributes:
        devices (list[str]): As many disks as the datastore was built from for a RAID level, or any number with none.
        wipe_devices (list[str] | Unset): Names each of devices holding data that may be erased.
    """

    devices: list[str]
    wipe_devices: list[str] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        devices = self.devices

        wipe_devices: list[str] | Unset = UNSET
        if not isinstance(self.wipe_devices, Unset):
            wipe_devices = self.wipe_devices

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "devices": devices,
            }
        )
        if wipe_devices is not UNSET:
            field_dict["wipe_devices"] = wipe_devices

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        devices = cast(list[str], d.pop("devices"))

        wipe_devices = cast(list[str], d.pop("wipe_devices", UNSET))

        add_datastore_disks_request = cls(
            devices=devices,
            wipe_devices=wipe_devices,
        )

        add_datastore_disks_request.additional_properties = d
        return add_datastore_disks_request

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
