from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="LoadBalancerVIP")


@_attrs_define
class LoadBalancerVIP:
    """The address the load balancer answers on.

    Attributes:
        cluster_id (str | Unset): For an address on the external network, the UUID of the cluster whose gateway serves
            it. Empty for an address on an attached network.
        external (bool | Unset): Whether the address is on the router's external network, so it is reached from outside.
        ip_address (str | Unset): The load balancer's address.
        network_id (str | Unset): The UUID of the network the address is on, empty when the caller may not read that
            network.
        network_name (str | Unset): The name of the network in network_id, for display, empty when network_id is.
    """

    cluster_id: str | Unset = UNSET
    external: bool | Unset = UNSET
    ip_address: str | Unset = UNSET
    network_id: str | Unset = UNSET
    network_name: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        cluster_id = self.cluster_id

        external = self.external

        ip_address = self.ip_address

        network_id = self.network_id

        network_name = self.network_name

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if cluster_id is not UNSET:
            field_dict["cluster_id"] = cluster_id
        if external is not UNSET:
            field_dict["external"] = external
        if ip_address is not UNSET:
            field_dict["ip_address"] = ip_address
        if network_id is not UNSET:
            field_dict["network_id"] = network_id
        if network_name is not UNSET:
            field_dict["network_name"] = network_name

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        cluster_id = d.pop("cluster_id", UNSET)

        external = d.pop("external", UNSET)

        ip_address = d.pop("ip_address", UNSET)

        network_id = d.pop("network_id", UNSET)

        network_name = d.pop("network_name", UNSET)

        load_balancer_vip = cls(
            cluster_id=cluster_id,
            external=external,
            ip_address=ip_address,
            network_id=network_id,
            network_name=network_name,
        )

        load_balancer_vip.additional_properties = d
        return load_balancer_vip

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
