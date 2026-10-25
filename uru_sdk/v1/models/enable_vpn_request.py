from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="EnableVPNRequest")


@_attrs_define
class EnableVPNRequest:
    """
    Attributes:
        external_network_id (str | Unset): The UUID of the external network the appliance gets its public address on.
            Defaults to the router's own gateway network.
        ip_address (str | Unset): The public IPv4 address the appliance takes on that network. Defaults to the next free
            address.
    """

    external_network_id: str | Unset = UNSET
    ip_address: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        external_network_id = self.external_network_id

        ip_address = self.ip_address

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if external_network_id is not UNSET:
            field_dict["external_network_id"] = external_network_id
        if ip_address is not UNSET:
            field_dict["ip_address"] = ip_address

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        external_network_id = d.pop("external_network_id", UNSET)

        ip_address = d.pop("ip_address", UNSET)

        enable_vpn_request = cls(
            external_network_id=external_network_id,
            ip_address=ip_address,
        )

        enable_vpn_request.additional_properties = d
        return enable_vpn_request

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
