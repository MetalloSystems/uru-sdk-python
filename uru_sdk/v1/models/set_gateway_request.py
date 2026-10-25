from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="SetGatewayRequest")


@_attrs_define
class SetGatewayRequest:
    """
    Attributes:
        network_id (str): The UUID of the external network the router reaches the outside through. It must be in the
            router's cluster.
        ip_address (str | Unset): The router's IPv4 address on that network. Omitted means the next free address. A
            taken address is refused with 409.
        snat_enabled (bool | Unset): Whether traffic from the attached networks leaves with the gateway address as its
            source. Omitted means true.
    """

    network_id: str
    ip_address: str | Unset = UNSET
    snat_enabled: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        network_id = self.network_id

        ip_address = self.ip_address

        snat_enabled = self.snat_enabled

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "network_id": network_id,
            }
        )
        if ip_address is not UNSET:
            field_dict["ip_address"] = ip_address
        if snat_enabled is not UNSET:
            field_dict["snat_enabled"] = snat_enabled

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        network_id = d.pop("network_id")

        ip_address = d.pop("ip_address", UNSET)

        snat_enabled = d.pop("snat_enabled", UNSET)

        set_gateway_request = cls(
            network_id=network_id,
            ip_address=ip_address,
            snat_enabled=snat_enabled,
        )

        set_gateway_request.additional_properties = d
        return set_gateway_request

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
