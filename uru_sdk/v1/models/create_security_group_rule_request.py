from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.create_security_group_rule_request_direction import CreateSecurityGroupRuleRequestDirection
from ..models.create_security_group_rule_request_protocol import CreateSecurityGroupRuleRequestProtocol
from ..types import UNSET, Unset

T = TypeVar("T", bound="CreateSecurityGroupRuleRequest")


@_attrs_define
class CreateSecurityGroupRuleRequest:
    """
    Attributes:
        direction (CreateSecurityGroupRuleRequestDirection): Which traffic the rule allows: ingress (into the VM,
            matched on the source address) or egress (out of the VM, matched on the destination address).
        protocol (CreateSecurityGroupRuleRequestProtocol): Tcp, udp, icmp (IPv4 ICMP) or any (every protocol).
        port_max (int | Unset): The last port of the range, 0 to 65535 and not below port_min. Only for tcp and udp, and
            set together with port_min.
        port_min (int | Unset): The first port of the range, 0 to 65535. Only for tcp and udp, and set together with
            port_max. Both omitted means all ports. For one port, set both to it.
        remote_cidr (str | Unset): The IPv4 range the rule matches. Set exactly one of remote_cidr and remote_group_id.
        remote_group_id (str | Unset): The UUID of a security group. The rule matches the addresses of its members. Set
            exactly one of remote_cidr and remote_group_id.
    """

    direction: CreateSecurityGroupRuleRequestDirection
    protocol: CreateSecurityGroupRuleRequestProtocol
    port_max: int | Unset = UNSET
    port_min: int | Unset = UNSET
    remote_cidr: str | Unset = UNSET
    remote_group_id: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        direction = self.direction.value

        protocol = self.protocol.value

        port_max = self.port_max

        port_min = self.port_min

        remote_cidr = self.remote_cidr

        remote_group_id = self.remote_group_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "direction": direction,
                "protocol": protocol,
            }
        )
        if port_max is not UNSET:
            field_dict["port_max"] = port_max
        if port_min is not UNSET:
            field_dict["port_min"] = port_min
        if remote_cidr is not UNSET:
            field_dict["remote_cidr"] = remote_cidr
        if remote_group_id is not UNSET:
            field_dict["remote_group_id"] = remote_group_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        direction = CreateSecurityGroupRuleRequestDirection(d.pop("direction"))

        protocol = CreateSecurityGroupRuleRequestProtocol(d.pop("protocol"))

        port_max = d.pop("port_max", UNSET)

        port_min = d.pop("port_min", UNSET)

        remote_cidr = d.pop("remote_cidr", UNSET)

        remote_group_id = d.pop("remote_group_id", UNSET)

        create_security_group_rule_request = cls(
            direction=direction,
            protocol=protocol,
            port_max=port_max,
            port_min=port_min,
            remote_cidr=remote_cidr,
            remote_group_id=remote_group_id,
        )

        create_security_group_rule_request.additional_properties = d
        return create_security_group_rule_request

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
