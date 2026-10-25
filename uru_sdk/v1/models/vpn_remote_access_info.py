from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="VPNRemoteAccessInfo")


@_attrs_define
class VPNRemoteAccessInfo:
    """
    Attributes:
        allowed_ips (list[str] | Unset): The networks in CIDR form that clients route into the tunnel: the router's
            networks and extra_subnets.
        client_cidr (str | Unset): The IPv4 network clients get their addresses from.
        client_count (int | Unset): The number of clients on this gateway.
        created_at (str | Unset): When remote access was turned on.
        dns_servers (list[str] | Unset): The DNS server addresses written into client configs.
        endpoint (str | Unset): The host:port client configs dial.
        endpoint_host (str | Unset): The host name or address set for client configs to dial. Omitted when the gateway's
            public address is used.
        extra_subnets (list[str] | Unset): The networks, in CIDR form, that clients route into the tunnel besides the
            router's networks.
        gateway_id (str | Unset): The UUID of the VPN gateway this remote access belongs to.
        listen_port (int | Unset): The UDP port the gateway listens on.
        public_key (str | Unset): The gateway's WireGuard public key, which clients pin.
        updated_at (str | Unset): When its settings were last changed.
    """

    allowed_ips: list[str] | Unset = UNSET
    client_cidr: str | Unset = UNSET
    client_count: int | Unset = UNSET
    created_at: str | Unset = UNSET
    dns_servers: list[str] | Unset = UNSET
    endpoint: str | Unset = UNSET
    endpoint_host: str | Unset = UNSET
    extra_subnets: list[str] | Unset = UNSET
    gateway_id: str | Unset = UNSET
    listen_port: int | Unset = UNSET
    public_key: str | Unset = UNSET
    updated_at: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        allowed_ips: list[str] | Unset = UNSET
        if not isinstance(self.allowed_ips, Unset):
            allowed_ips = self.allowed_ips

        client_cidr = self.client_cidr

        client_count = self.client_count

        created_at = self.created_at

        dns_servers: list[str] | Unset = UNSET
        if not isinstance(self.dns_servers, Unset):
            dns_servers = self.dns_servers

        endpoint = self.endpoint

        endpoint_host = self.endpoint_host

        extra_subnets: list[str] | Unset = UNSET
        if not isinstance(self.extra_subnets, Unset):
            extra_subnets = self.extra_subnets

        gateway_id = self.gateway_id

        listen_port = self.listen_port

        public_key = self.public_key

        updated_at = self.updated_at

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if allowed_ips is not UNSET:
            field_dict["allowed_ips"] = allowed_ips
        if client_cidr is not UNSET:
            field_dict["client_cidr"] = client_cidr
        if client_count is not UNSET:
            field_dict["client_count"] = client_count
        if created_at is not UNSET:
            field_dict["created_at"] = created_at
        if dns_servers is not UNSET:
            field_dict["dns_servers"] = dns_servers
        if endpoint is not UNSET:
            field_dict["endpoint"] = endpoint
        if endpoint_host is not UNSET:
            field_dict["endpoint_host"] = endpoint_host
        if extra_subnets is not UNSET:
            field_dict["extra_subnets"] = extra_subnets
        if gateway_id is not UNSET:
            field_dict["gateway_id"] = gateway_id
        if listen_port is not UNSET:
            field_dict["listen_port"] = listen_port
        if public_key is not UNSET:
            field_dict["public_key"] = public_key
        if updated_at is not UNSET:
            field_dict["updated_at"] = updated_at

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        allowed_ips = cast(list[str], d.pop("allowed_ips", UNSET))

        client_cidr = d.pop("client_cidr", UNSET)

        client_count = d.pop("client_count", UNSET)

        created_at = d.pop("created_at", UNSET)

        dns_servers = cast(list[str], d.pop("dns_servers", UNSET))

        endpoint = d.pop("endpoint", UNSET)

        endpoint_host = d.pop("endpoint_host", UNSET)

        extra_subnets = cast(list[str], d.pop("extra_subnets", UNSET))

        gateway_id = d.pop("gateway_id", UNSET)

        listen_port = d.pop("listen_port", UNSET)

        public_key = d.pop("public_key", UNSET)

        updated_at = d.pop("updated_at", UNSET)

        vpn_remote_access_info = cls(
            allowed_ips=allowed_ips,
            client_cidr=client_cidr,
            client_count=client_count,
            created_at=created_at,
            dns_servers=dns_servers,
            endpoint=endpoint,
            endpoint_host=endpoint_host,
            extra_subnets=extra_subnets,
            gateway_id=gateway_id,
            listen_port=listen_port,
            public_key=public_key,
            updated_at=updated_at,
        )

        vpn_remote_access_info.additional_properties = d
        return vpn_remote_access_info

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
