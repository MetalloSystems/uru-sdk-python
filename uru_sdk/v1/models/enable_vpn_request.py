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
        cluster_id (str | Unset): The cluster the appliance runs in, one of the router's clusters (422 otherwise). The
            router's networks in its other clusters reach it over the overlay. Omitted means the router's one cluster, and
            is refused (422) when the router is in several.
        external_network_id (str | Unset): The UUID of the external network the appliance gets its public address on.
            Defaults to the router's own gateway network.
        ip_address (str | Unset): The public IPv4 address the appliance takes on that network. Defaults to a free
            address picked at random.
    """

    cluster_id: str | Unset = UNSET
    external_network_id: str | Unset = UNSET
    ip_address: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        cluster_id = self.cluster_id

        external_network_id = self.external_network_id

        ip_address = self.ip_address

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if cluster_id is not UNSET:
            field_dict["cluster_id"] = cluster_id
        if external_network_id is not UNSET:
            field_dict["external_network_id"] = external_network_id
        if ip_address is not UNSET:
            field_dict["ip_address"] = ip_address

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        cluster_id = d.pop("cluster_id", UNSET)

        external_network_id = d.pop("external_network_id", UNSET)

        ip_address = d.pop("ip_address", UNSET)

        enable_vpn_request = cls(
            cluster_id=cluster_id,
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
