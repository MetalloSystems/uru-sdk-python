from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="TunnelPeer")


@_attrs_define
class TunnelPeer:
    """
    Attributes:
        address (str | Unset): The member's address in the tunnel.
        endpoint (str | Unset): The address and UDP port the node dials.
        public_key (str | Unset): The member's WireGuard public key, base64.
    """

    address: str | Unset = UNSET
    endpoint: str | Unset = UNSET
    public_key: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        address = self.address

        endpoint = self.endpoint

        public_key = self.public_key

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if address is not UNSET:
            field_dict["address"] = address
        if endpoint is not UNSET:
            field_dict["endpoint"] = endpoint
        if public_key is not UNSET:
            field_dict["public_key"] = public_key

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        address = d.pop("address", UNSET)

        endpoint = d.pop("endpoint", UNSET)

        public_key = d.pop("public_key", UNSET)

        tunnel_peer = cls(
            address=address,
            endpoint=endpoint,
            public_key=public_key,
        )

        tunnel_peer.additional_properties = d
        return tunnel_peer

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
