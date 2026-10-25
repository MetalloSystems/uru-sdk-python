from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="ReportedNIC")


@_attrs_define
class ReportedNIC:
    """
    Attributes:
        in_bridge (bool | Unset): True when the NIC is already a port of a virtual switch bridge (mgmt, or an uplink's),
            so it cannot be claimed for another uplink. A node on a release too old to report it answers false for every
            NIC.
        mac_address (str | Unset): The NIC's MAC address.
        mtu (int | Unset): The NIC's current MTU; 0 from a node on a release too old to report it.
        name (str | Unset): The NIC's device name on the node, such as "eno1".
        up (bool | Unset): True when the NIC has a link.
    """

    in_bridge: bool | Unset = UNSET
    mac_address: str | Unset = UNSET
    mtu: int | Unset = UNSET
    name: str | Unset = UNSET
    up: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        in_bridge = self.in_bridge

        mac_address = self.mac_address

        mtu = self.mtu

        name = self.name

        up = self.up

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if in_bridge is not UNSET:
            field_dict["in_bridge"] = in_bridge
        if mac_address is not UNSET:
            field_dict["mac_address"] = mac_address
        if mtu is not UNSET:
            field_dict["mtu"] = mtu
        if name is not UNSET:
            field_dict["name"] = name
        if up is not UNSET:
            field_dict["up"] = up

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        in_bridge = d.pop("in_bridge", UNSET)

        mac_address = d.pop("mac_address", UNSET)

        mtu = d.pop("mtu", UNSET)

        name = d.pop("name", UNSET)

        up = d.pop("up", UNSET)

        reported_nic = cls(
            in_bridge=in_bridge,
            mac_address=mac_address,
            mtu=mtu,
            name=name,
            up=up,
        )

        reported_nic.additional_properties = d
        return reported_nic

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
