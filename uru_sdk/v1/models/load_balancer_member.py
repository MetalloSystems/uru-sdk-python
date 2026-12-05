from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.load_balancer_member_health import LoadBalancerMemberHealth


T = TypeVar("T", bound="LoadBalancerMember")


@_attrs_define
class LoadBalancerMember:
    """
    Attributes:
        health (list[LoadBalancerMemberHealth] | Unset): The member's health on each listener, read when the load
            balancer is.
        ip_address (str | Unset): The port's address, which traffic is forwarded to.
        network_id (str | Unset): The UUID of the network the port is on, empty when the caller may not read that
            network.
        port_id (str | Unset): The UUID of the member's port.
        vm_id (str | Unset): The UUID of the VM the port belongs to, left out when the caller may not read that VM.
    """

    health: list[LoadBalancerMemberHealth] | Unset = UNSET
    ip_address: str | Unset = UNSET
    network_id: str | Unset = UNSET
    port_id: str | Unset = UNSET
    vm_id: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        health: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.health, Unset):
            health = []
            for health_item_data in self.health:
                health_item = health_item_data.to_dict()
                health.append(health_item)

        ip_address = self.ip_address

        network_id = self.network_id

        port_id = self.port_id

        vm_id = self.vm_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if health is not UNSET:
            field_dict["health"] = health
        if ip_address is not UNSET:
            field_dict["ip_address"] = ip_address
        if network_id is not UNSET:
            field_dict["network_id"] = network_id
        if port_id is not UNSET:
            field_dict["port_id"] = port_id
        if vm_id is not UNSET:
            field_dict["vm_id"] = vm_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.load_balancer_member_health import LoadBalancerMemberHealth

        d = dict(src_dict)
        _health = d.pop("health", UNSET)
        health: list[LoadBalancerMemberHealth] | Unset = UNSET
        if _health is not UNSET:
            health = []
            for health_item_data in _health:
                health_item = LoadBalancerMemberHealth.from_dict(health_item_data)

                health.append(health_item)

        ip_address = d.pop("ip_address", UNSET)

        network_id = d.pop("network_id", UNSET)

        port_id = d.pop("port_id", UNSET)

        vm_id = d.pop("vm_id", UNSET)

        load_balancer_member = cls(
            health=health,
            ip_address=ip_address,
            network_id=network_id,
            port_id=port_id,
            vm_id=vm_id,
        )

        load_balancer_member.additional_properties = d
        return load_balancer_member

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
