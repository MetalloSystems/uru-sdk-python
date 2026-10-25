from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="StaticRouteInfo")


@_attrs_define
class StaticRouteInfo:
    """
    Attributes:
        next_hop (str | Unset): The IP address traffic for Prefix is sent to.
        prefix (str | Unset): The destination subnet in CIDR form, for example "192.168.50.0/24".
        router_id (str | Unset): The UUID of the router that holds the route.
        uuid (str | Unset): The route's id.
        vpn_connection_id (str | Unset): Set on a route a site-to-site VPN connection holds (towards its remote
            subnets); only editing that connection changes it.
        vpn_remote_access (bool | Unset): Set on the route to a VPN gateway's remote-access client pool; only the
            gateway's remote access changes it.
    """

    next_hop: str | Unset = UNSET
    prefix: str | Unset = UNSET
    router_id: str | Unset = UNSET
    uuid: str | Unset = UNSET
    vpn_connection_id: str | Unset = UNSET
    vpn_remote_access: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        next_hop = self.next_hop

        prefix = self.prefix

        router_id = self.router_id

        uuid = self.uuid

        vpn_connection_id = self.vpn_connection_id

        vpn_remote_access = self.vpn_remote_access

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if next_hop is not UNSET:
            field_dict["next_hop"] = next_hop
        if prefix is not UNSET:
            field_dict["prefix"] = prefix
        if router_id is not UNSET:
            field_dict["router_id"] = router_id
        if uuid is not UNSET:
            field_dict["uuid"] = uuid
        if vpn_connection_id is not UNSET:
            field_dict["vpn_connection_id"] = vpn_connection_id
        if vpn_remote_access is not UNSET:
            field_dict["vpn_remote_access"] = vpn_remote_access

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        next_hop = d.pop("next_hop", UNSET)

        prefix = d.pop("prefix", UNSET)

        router_id = d.pop("router_id", UNSET)

        uuid = d.pop("uuid", UNSET)

        vpn_connection_id = d.pop("vpn_connection_id", UNSET)

        vpn_remote_access = d.pop("vpn_remote_access", UNSET)

        static_route_info = cls(
            next_hop=next_hop,
            prefix=prefix,
            router_id=router_id,
            uuid=uuid,
            vpn_connection_id=vpn_connection_id,
            vpn_remote_access=vpn_remote_access,
        )

        static_route_info.additional_properties = d
        return static_route_info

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
