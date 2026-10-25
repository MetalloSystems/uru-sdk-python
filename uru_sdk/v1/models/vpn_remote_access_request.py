from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="VPNRemoteAccessRequest")


@_attrs_define
class VPNRemoteAccessRequest:
    """
    Attributes:
        client_cidr (str | Unset): The IPv4 network clients get their addresses from, from /16 to /29. The first host is
            the gateway's. Defaults to 100.96.0.0/24.
        dns_servers (list[str] | Unset): IPv4 addresses of DNS servers written into client configs. At most 3.
        endpoint_host (str | Unset): The IPv4 address or DNS name client configs dial. Omit it to use the gateway's
            public address.
        extra_subnets (list[str] | Unset): IPv4 networks in CIDR form, at most 32, that clients route into the tunnel
            besides the router's networks. They may not overlap client_cidr.
        listen_port (int | Unset): The UDP port the gateway listens on, 1 to 65535 except 500 and 4500. Defaults to
            51820.
    """

    client_cidr: str | Unset = UNSET
    dns_servers: list[str] | Unset = UNSET
    endpoint_host: str | Unset = UNSET
    extra_subnets: list[str] | Unset = UNSET
    listen_port: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        client_cidr = self.client_cidr

        dns_servers: list[str] | Unset = UNSET
        if not isinstance(self.dns_servers, Unset):
            dns_servers = self.dns_servers

        endpoint_host = self.endpoint_host

        extra_subnets: list[str] | Unset = UNSET
        if not isinstance(self.extra_subnets, Unset):
            extra_subnets = self.extra_subnets

        listen_port = self.listen_port

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if client_cidr is not UNSET:
            field_dict["client_cidr"] = client_cidr
        if dns_servers is not UNSET:
            field_dict["dns_servers"] = dns_servers
        if endpoint_host is not UNSET:
            field_dict["endpoint_host"] = endpoint_host
        if extra_subnets is not UNSET:
            field_dict["extra_subnets"] = extra_subnets
        if listen_port is not UNSET:
            field_dict["listen_port"] = listen_port

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        client_cidr = d.pop("client_cidr", UNSET)

        dns_servers = cast(list[str], d.pop("dns_servers", UNSET))

        endpoint_host = d.pop("endpoint_host", UNSET)

        extra_subnets = cast(list[str], d.pop("extra_subnets", UNSET))

        listen_port = d.pop("listen_port", UNSET)

        vpn_remote_access_request = cls(
            client_cidr=client_cidr,
            dns_servers=dns_servers,
            endpoint_host=endpoint_host,
            extra_subnets=extra_subnets,
            listen_port=listen_port,
        )

        vpn_remote_access_request.additional_properties = d
        return vpn_remote_access_request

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
