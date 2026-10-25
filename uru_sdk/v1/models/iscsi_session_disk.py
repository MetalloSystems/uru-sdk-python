from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="ISCSISessionDisk")


@_attrs_define
class ISCSISessionDisk:
    """
    Attributes:
        device (str | Unset): The SCSI disk the LUN shows as, e.g. "sdb".
        multipath (str | Unset): The map joining the LUN's paths, named by its WWID, empty while no map holds the disk.
    """

    device: str | Unset = UNSET
    multipath: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        device = self.device

        multipath = self.multipath

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if device is not UNSET:
            field_dict["device"] = device
        if multipath is not UNSET:
            field_dict["multipath"] = multipath

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        device = d.pop("device", UNSET)

        multipath = d.pop("multipath", UNSET)

        iscsi_session_disk = cls(
            device=device,
            multipath=multipath,
        )

        iscsi_session_disk.additional_properties = d
        return iscsi_session_disk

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
