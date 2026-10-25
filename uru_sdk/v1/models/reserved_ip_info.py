from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="ReservedIPInfo")


@_attrs_define
class ReservedIPInfo:
    """
    Attributes:
        cluster_id (str | Unset): The UUID of the cluster of the external network.
        created_at (str | Unset): When the address was reserved.
        fixed_ip (str | Unset): The port's own private address, which traffic to ip_address is sent to. Set only while
            the address is associated.
        ip_address (str | Unset): The reserved public address.
        network_id (str | Unset): The external network the address belongs to.
        network_name (str | Unset): The name of the network in network_id, for display.
        port_id (str | Unset): The UUID of the port the address maps to. Set only while the address is associated.
        router_id (str | Unset): The UUID of the router that applies the address translation. Set only while the address
            is associated.
        uuid (str | Unset): The reserved IP's UUID.
        vm_id (str | Unset): The UUID of the VM that owns that port. Set only while the address is associated.
    """

    cluster_id: str | Unset = UNSET
    created_at: str | Unset = UNSET
    fixed_ip: str | Unset = UNSET
    ip_address: str | Unset = UNSET
    network_id: str | Unset = UNSET
    network_name: str | Unset = UNSET
    port_id: str | Unset = UNSET
    router_id: str | Unset = UNSET
    uuid: str | Unset = UNSET
    vm_id: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        cluster_id = self.cluster_id

        created_at = self.created_at

        fixed_ip = self.fixed_ip

        ip_address = self.ip_address

        network_id = self.network_id

        network_name = self.network_name

        port_id = self.port_id

        router_id = self.router_id

        uuid = self.uuid

        vm_id = self.vm_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if cluster_id is not UNSET:
            field_dict["cluster_id"] = cluster_id
        if created_at is not UNSET:
            field_dict["created_at"] = created_at
        if fixed_ip is not UNSET:
            field_dict["fixed_ip"] = fixed_ip
        if ip_address is not UNSET:
            field_dict["ip_address"] = ip_address
        if network_id is not UNSET:
            field_dict["network_id"] = network_id
        if network_name is not UNSET:
            field_dict["network_name"] = network_name
        if port_id is not UNSET:
            field_dict["port_id"] = port_id
        if router_id is not UNSET:
            field_dict["router_id"] = router_id
        if uuid is not UNSET:
            field_dict["uuid"] = uuid
        if vm_id is not UNSET:
            field_dict["vm_id"] = vm_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        cluster_id = d.pop("cluster_id", UNSET)

        created_at = d.pop("created_at", UNSET)

        fixed_ip = d.pop("fixed_ip", UNSET)

        ip_address = d.pop("ip_address", UNSET)

        network_id = d.pop("network_id", UNSET)

        network_name = d.pop("network_name", UNSET)

        port_id = d.pop("port_id", UNSET)

        router_id = d.pop("router_id", UNSET)

        uuid = d.pop("uuid", UNSET)

        vm_id = d.pop("vm_id", UNSET)

        reserved_ip_info = cls(
            cluster_id=cluster_id,
            created_at=created_at,
            fixed_ip=fixed_ip,
            ip_address=ip_address,
            network_id=network_id,
            network_name=network_name,
            port_id=port_id,
            router_id=router_id,
            uuid=uuid,
            vm_id=vm_id,
        )

        reserved_ip_info.additional_properties = d
        return reserved_ip_info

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
