from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="SetupKeyTrust")


@_attrs_define
class SetupKeyTrust:
    """
    Attributes:
        ca_pem (str | Unset): Control's CA bundle, PEM, which the node trusts when it redeems.
        node_url (str | Unset): The URL nodes reach control at.
        proof (str | Unset): The hex HMAC-SHA256 over the CA bundle, the node URL and the nonce the node sent.
    """

    ca_pem: str | Unset = UNSET
    node_url: str | Unset = UNSET
    proof: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        ca_pem = self.ca_pem

        node_url = self.node_url

        proof = self.proof

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if ca_pem is not UNSET:
            field_dict["ca_pem"] = ca_pem
        if node_url is not UNSET:
            field_dict["node_url"] = node_url
        if proof is not UNSET:
            field_dict["proof"] = proof

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        ca_pem = d.pop("ca_pem", UNSET)

        node_url = d.pop("node_url", UNSET)

        proof = d.pop("proof", UNSET)

        setup_key_trust = cls(
            ca_pem=ca_pem,
            node_url=node_url,
            proof=proof,
        )

        setup_key_trust.additional_properties = d
        return setup_key_trust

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
