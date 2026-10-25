from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="BackupInterface")


@_attrs_define
class BackupInterface:
    """
    Attributes:
        guessed (bool | Unset): Marks a network_id an old backup only implies: it recorded the uplink the NIC was on but
            not its VLAN, so this is the uplink's untagged network, which may not be the one the NIC was on.
        mac_address (str | Unset): The NIC's MAC address when the backup was taken. A restore maps a NIC to another
            network by this address.
        network_id (str | Unset): Where a restore puts the NIC by default: the network it was frozen on, or the one an
            old backup's wiring names. Empty when that network no longer exists, so the restore has to map the NIC.
    """

    guessed: bool | Unset = UNSET
    mac_address: str | Unset = UNSET
    network_id: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        guessed = self.guessed

        mac_address = self.mac_address

        network_id = self.network_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if guessed is not UNSET:
            field_dict["guessed"] = guessed
        if mac_address is not UNSET:
            field_dict["mac_address"] = mac_address
        if network_id is not UNSET:
            field_dict["network_id"] = network_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        guessed = d.pop("guessed", UNSET)

        mac_address = d.pop("mac_address", UNSET)

        network_id = d.pop("network_id", UNSET)

        backup_interface = cls(
            guessed=guessed,
            mac_address=mac_address,
            network_id=network_id,
        )

        backup_interface.additional_properties = d
        return backup_interface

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
