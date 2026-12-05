from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="LoadBalancerVIPRequest")


@_attrs_define
class LoadBalancerVIPRequest:
    """Where the load balancer answers.

    Attributes:
        network_id (str): The UUID of the network the address is on: the router's external network, reached from
            outside, or an overlay network attached to the router.
        cluster_id (str | Unset): For an address on the external network, the UUID of the cluster whose gateway serves
            it, one the router has a gateway in. Omitted means the router's own cluster. Refused (422) for an address on an
            attached network.
        ip_address (str | Unset): The IPv4 address to answer on. Omitted means the next free address of the network. A
            taken address is refused with 409.
    """

    network_id: str
    cluster_id: str | Unset = UNSET
    ip_address: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        network_id = self.network_id

        cluster_id = self.cluster_id

        ip_address = self.ip_address

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "network_id": network_id,
            }
        )
        if cluster_id is not UNSET:
            field_dict["cluster_id"] = cluster_id
        if ip_address is not UNSET:
            field_dict["ip_address"] = ip_address

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        network_id = d.pop("network_id")

        cluster_id = d.pop("cluster_id", UNSET)

        ip_address = d.pop("ip_address", UNSET)

        load_balancer_vip_request = cls(
            network_id=network_id,
            cluster_id=cluster_id,
            ip_address=ip_address,
        )

        load_balancer_vip_request.additional_properties = d
        return load_balancer_vip_request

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
