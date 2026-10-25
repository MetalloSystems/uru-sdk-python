from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.security_group_rule_info_direction import SecurityGroupRuleInfoDirection
from ..models.security_group_rule_info_protocol import SecurityGroupRuleInfoProtocol
from ..types import UNSET, Unset

T = TypeVar("T", bound="SecurityGroupRuleInfo")


@_attrs_define
class SecurityGroupRuleInfo:
    """
    Attributes:
        direction (SecurityGroupRuleInfoDirection | Unset): Which traffic the rule allows: ingress (into the VM, matched
            on the source address) or egress (out of the VM, matched on the destination address).
        port_max (int | Unset): The last port of the allowed range, 0 to 65535, never below port_min. Omitted under the
            same conditions as port_min. A single port has port_min equal to port_max.
        port_min (int | Unset): The first port of the allowed range, 0 to 65535. The range applies to the destination
            port. Only tcp and udp rules have it. Omitted together with port_max means all ports, and always for icmp and
            any.
        protocol (SecurityGroupRuleInfoProtocol | Unset): Tcp, udp, icmp (IPv4 ICMP) or any (every IP protocol).
        remote_cidr (str | Unset): The IPv4 range the rule matches. Set when the rule is defined by an address range, in
            which case remote_group_id is omitted.
        remote_group_id (str | Unset): The UUID of another security group. The rule matches the addresses of that
            group's members. Set when the rule is defined by a group, in which case remote_cidr is omitted. Exactly one of
            the two is set.
        security_group_id (str | Unset): The UUID of the security group the rule belongs to.
        uuid (str | Unset): The rule's ID.
    """

    direction: SecurityGroupRuleInfoDirection | Unset = UNSET
    port_max: int | Unset = UNSET
    port_min: int | Unset = UNSET
    protocol: SecurityGroupRuleInfoProtocol | Unset = UNSET
    remote_cidr: str | Unset = UNSET
    remote_group_id: str | Unset = UNSET
    security_group_id: str | Unset = UNSET
    uuid: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        direction: str | Unset = UNSET
        if not isinstance(self.direction, Unset):
            direction = self.direction.value

        port_max = self.port_max

        port_min = self.port_min

        protocol: str | Unset = UNSET
        if not isinstance(self.protocol, Unset):
            protocol = self.protocol.value

        remote_cidr = self.remote_cidr

        remote_group_id = self.remote_group_id

        security_group_id = self.security_group_id

        uuid = self.uuid

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if direction is not UNSET:
            field_dict["direction"] = direction
        if port_max is not UNSET:
            field_dict["port_max"] = port_max
        if port_min is not UNSET:
            field_dict["port_min"] = port_min
        if protocol is not UNSET:
            field_dict["protocol"] = protocol
        if remote_cidr is not UNSET:
            field_dict["remote_cidr"] = remote_cidr
        if remote_group_id is not UNSET:
            field_dict["remote_group_id"] = remote_group_id
        if security_group_id is not UNSET:
            field_dict["security_group_id"] = security_group_id
        if uuid is not UNSET:
            field_dict["uuid"] = uuid

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _direction = d.pop("direction", UNSET)
        direction: SecurityGroupRuleInfoDirection | Unset
        if isinstance(_direction, Unset):
            direction = UNSET
        else:
            direction = SecurityGroupRuleInfoDirection(_direction)

        port_max = d.pop("port_max", UNSET)

        port_min = d.pop("port_min", UNSET)

        _protocol = d.pop("protocol", UNSET)
        protocol: SecurityGroupRuleInfoProtocol | Unset
        if isinstance(_protocol, Unset):
            protocol = UNSET
        else:
            protocol = SecurityGroupRuleInfoProtocol(_protocol)

        remote_cidr = d.pop("remote_cidr", UNSET)

        remote_group_id = d.pop("remote_group_id", UNSET)

        security_group_id = d.pop("security_group_id", UNSET)

        uuid = d.pop("uuid", UNSET)

        security_group_rule_info = cls(
            direction=direction,
            port_max=port_max,
            port_min=port_min,
            protocol=protocol,
            remote_cidr=remote_cidr,
            remote_group_id=remote_group_id,
            security_group_id=security_group_id,
            uuid=uuid,
        )

        security_group_rule_info.additional_properties = d
        return security_group_rule_info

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
