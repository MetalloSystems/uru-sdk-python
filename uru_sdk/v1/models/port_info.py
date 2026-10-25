from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="PortInfo")


@_attrs_define
class PortInfo:
    """
    Attributes:
        egress_burst_mbps (float | Unset): The burst allowed above the egress rate, in megabits. 0 means none is set.
        egress_rate_mbps (float | Unset): Limits traffic sent from the port, in megabits per second. 0 means no limit.
        ingress_burst_mbps (float | Unset): The burst allowed above the ingress rate, in megabits. 0 means none is set.
        ingress_rate_mbps (float | Unset): Limits traffic delivered to the port, in megabits per second. 0 means no
            limit.
        ip_address (str | Unset): The IPv4 address the port holds on its network. Empty when the network has no managed
            subnet.
        mac_address (str | Unset): The port's MAC address.
        name (str | Unset): The port's name.
        network_id (str | Unset): The UUID of the network the port belongs to.
        port_security_enabled (bool | Unset): True when the port may only send with its own MAC and IP address.
        tap_dev (str | Unset): The name of the virtual interface on the node that carries the port, "tap" followed by 11
            characters of the port's id. Set once the port is configured on the network.
        uuid (str | Unset): The port's id.
    """

    egress_burst_mbps: float | Unset = UNSET
    egress_rate_mbps: float | Unset = UNSET
    ingress_burst_mbps: float | Unset = UNSET
    ingress_rate_mbps: float | Unset = UNSET
    ip_address: str | Unset = UNSET
    mac_address: str | Unset = UNSET
    name: str | Unset = UNSET
    network_id: str | Unset = UNSET
    port_security_enabled: bool | Unset = UNSET
    tap_dev: str | Unset = UNSET
    uuid: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        egress_burst_mbps = self.egress_burst_mbps

        egress_rate_mbps = self.egress_rate_mbps

        ingress_burst_mbps = self.ingress_burst_mbps

        ingress_rate_mbps = self.ingress_rate_mbps

        ip_address = self.ip_address

        mac_address = self.mac_address

        name = self.name

        network_id = self.network_id

        port_security_enabled = self.port_security_enabled

        tap_dev = self.tap_dev

        uuid = self.uuid

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if egress_burst_mbps is not UNSET:
            field_dict["egress_burst_mbps"] = egress_burst_mbps
        if egress_rate_mbps is not UNSET:
            field_dict["egress_rate_mbps"] = egress_rate_mbps
        if ingress_burst_mbps is not UNSET:
            field_dict["ingress_burst_mbps"] = ingress_burst_mbps
        if ingress_rate_mbps is not UNSET:
            field_dict["ingress_rate_mbps"] = ingress_rate_mbps
        if ip_address is not UNSET:
            field_dict["ip_address"] = ip_address
        if mac_address is not UNSET:
            field_dict["mac_address"] = mac_address
        if name is not UNSET:
            field_dict["name"] = name
        if network_id is not UNSET:
            field_dict["network_id"] = network_id
        if port_security_enabled is not UNSET:
            field_dict["port_security_enabled"] = port_security_enabled
        if tap_dev is not UNSET:
            field_dict["tap_dev"] = tap_dev
        if uuid is not UNSET:
            field_dict["uuid"] = uuid

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        egress_burst_mbps = d.pop("egress_burst_mbps", UNSET)

        egress_rate_mbps = d.pop("egress_rate_mbps", UNSET)

        ingress_burst_mbps = d.pop("ingress_burst_mbps", UNSET)

        ingress_rate_mbps = d.pop("ingress_rate_mbps", UNSET)

        ip_address = d.pop("ip_address", UNSET)

        mac_address = d.pop("mac_address", UNSET)

        name = d.pop("name", UNSET)

        network_id = d.pop("network_id", UNSET)

        port_security_enabled = d.pop("port_security_enabled", UNSET)

        tap_dev = d.pop("tap_dev", UNSET)

        uuid = d.pop("uuid", UNSET)

        port_info = cls(
            egress_burst_mbps=egress_burst_mbps,
            egress_rate_mbps=egress_rate_mbps,
            ingress_burst_mbps=ingress_burst_mbps,
            ingress_rate_mbps=ingress_rate_mbps,
            ip_address=ip_address,
            mac_address=mac_address,
            name=name,
            network_id=network_id,
            port_security_enabled=port_security_enabled,
            tap_dev=tap_dev,
            uuid=uuid,
        )

        port_info.additional_properties = d
        return port_info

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
