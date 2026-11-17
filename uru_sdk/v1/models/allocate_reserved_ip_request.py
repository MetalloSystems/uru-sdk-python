from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="AllocateReservedIPRequest")


@_attrs_define
class AllocateReservedIPRequest:
    """
    Attributes:
        network_id (str): The UUID of the external network to take the address from.
        cluster_id (str | Unset): The cluster the reserved IP is for, one of the network's clusters (422 otherwise).
            Omitted means the network's only cluster, and is refused (422) when the network is in several.
        ip_address (str | Unset): The IPv4 address to claim. Omitted means a free address picked at random. A taken
            address is refused with 409.
    """

    network_id: str
    cluster_id: str | Unset = UNSET
    ip_address: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        network_id = self.network_id

        cluster_id = self.cluster_id

        ip_address = self.ip_address

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "network_id": network_id,
            }
        )
        if cluster_id is not UNSET:
            field_dict["cluster_id"] = cluster_id
        if ip_address is not UNSET:
            field_dict["ip_address"] = ip_address

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        network_id = d.pop("network_id")

        cluster_id = d.pop("cluster_id", UNSET)

        ip_address = d.pop("ip_address", UNSET)

        allocate_reserved_ip_request = cls(
            network_id=network_id,
            cluster_id=cluster_id,
            ip_address=ip_address,
        )

        allocate_reserved_ip_request.additional_properties = d
        return allocate_reserved_ip_request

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
