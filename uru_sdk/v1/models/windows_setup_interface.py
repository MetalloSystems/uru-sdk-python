from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="WindowsSetupInterface")


@_attrs_define
class WindowsSetupInterface:
    """
    Attributes:
        addresses (list[str] | Unset): Each address with its prefix length, as 10.0.0.15/24.
        dns_servers (list[str] | Unset): Up to 4 DNS servers.
        gateway (str | Unset): The default gateway, inside one of the addresses' subnets. Omitted for none.
        nic (int | Unset): The NIC's place among the VM's NICs, 1 for the first, as GET /vms/{id} lists them.
    """

    addresses: list[str] | Unset = UNSET
    dns_servers: list[str] | Unset = UNSET
    gateway: str | Unset = UNSET
    nic: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        addresses: list[str] | Unset = UNSET
        if not isinstance(self.addresses, Unset):
            addresses = self.addresses

        dns_servers: list[str] | Unset = UNSET
        if not isinstance(self.dns_servers, Unset):
            dns_servers = self.dns_servers

        gateway = self.gateway

        nic = self.nic

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if addresses is not UNSET:
            field_dict["addresses"] = addresses
        if dns_servers is not UNSET:
            field_dict["dns_servers"] = dns_servers
        if gateway is not UNSET:
            field_dict["gateway"] = gateway
        if nic is not UNSET:
            field_dict["nic"] = nic

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        addresses = cast(list[str], d.pop("addresses", UNSET))

        dns_servers = cast(list[str], d.pop("dns_servers", UNSET))

        gateway = d.pop("gateway", UNSET)

        nic = d.pop("nic", UNSET)

        windows_setup_interface = cls(
            addresses=addresses,
            dns_servers=dns_servers,
            gateway=gateway,
            nic=nic,
        )

        windows_setup_interface.additional_properties = d
        return windows_setup_interface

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
