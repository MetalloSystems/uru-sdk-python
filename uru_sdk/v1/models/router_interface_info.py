from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="RouterInterfaceInfo")


@_attrs_define
class RouterInterfaceInfo:
    """
    Attributes:
        ip_address (str | Unset): The router's address on that network, which is the network's gateway.
        mac_address (str | Unset): The interface's MAC address.
        network_id (str | Unset): The UUID of the network the interface is attached to.
        router_id (str | Unset): The UUID of the router the interface belongs to.
        uuid (str | Unset): The interface's id.
    """

    ip_address: str | Unset = UNSET
    mac_address: str | Unset = UNSET
    network_id: str | Unset = UNSET
    router_id: str | Unset = UNSET
    uuid: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        ip_address = self.ip_address

        mac_address = self.mac_address

        network_id = self.network_id

        router_id = self.router_id

        uuid = self.uuid

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if ip_address is not UNSET:
            field_dict["ip_address"] = ip_address
        if mac_address is not UNSET:
            field_dict["mac_address"] = mac_address
        if network_id is not UNSET:
            field_dict["network_id"] = network_id
        if router_id is not UNSET:
            field_dict["router_id"] = router_id
        if uuid is not UNSET:
            field_dict["uuid"] = uuid

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        ip_address = d.pop("ip_address", UNSET)

        mac_address = d.pop("mac_address", UNSET)

        network_id = d.pop("network_id", UNSET)

        router_id = d.pop("router_id", UNSET)

        uuid = d.pop("uuid", UNSET)

        router_interface_info = cls(
            ip_address=ip_address,
            mac_address=mac_address,
            network_id=network_id,
            router_id=router_id,
            uuid=uuid,
        )

        router_interface_info.additional_properties = d
        return router_interface_info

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
