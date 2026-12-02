from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="RedeemSetupTokenBody")


@_attrs_define
class RedeemSetupTokenBody:
    """
    Attributes:
        token (str): The setup key the node enrolls with.
        csr (str | Unset): The node's certificate signing request (PEM, CN = node UUID), signed by control's cluster CA
            into the node's mutual-TLS identity. Optional: a pre-PKI installer sends none.
        previous_cert (str | Unset): The current certificate (PEM) of a node already in the cluster that enrolls itself
            again.
        proof (list[int] | Unset): How such a node shows the request is its own: the base64 of its private key's ECDSA
            signature over the SHA-256 of csr.
        wg_public_key (str | Unset): The node's WireGuard public key (base64, as wg prints it), which a control plane
            that carries nodes over WireGuard requires, and answers with the node's tunnel.
    """

    token: str
    csr: str | Unset = UNSET
    previous_cert: str | Unset = UNSET
    proof: list[int] | Unset = UNSET
    wg_public_key: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        token = self.token

        csr = self.csr

        previous_cert = self.previous_cert

        proof: list[int] | Unset = UNSET
        if not isinstance(self.proof, Unset):
            proof = self.proof

        wg_public_key = self.wg_public_key

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "token": token,
            }
        )
        if csr is not UNSET:
            field_dict["csr"] = csr
        if previous_cert is not UNSET:
            field_dict["previous_cert"] = previous_cert
        if proof is not UNSET:
            field_dict["proof"] = proof
        if wg_public_key is not UNSET:
            field_dict["wg_public_key"] = wg_public_key

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        token = d.pop("token")

        csr = d.pop("csr", UNSET)

        previous_cert = d.pop("previous_cert", UNSET)

        proof = cast(list[int], d.pop("proof", UNSET))

        wg_public_key = d.pop("wg_public_key", UNSET)

        redeem_setup_token_body = cls(
            token=token,
            csr=csr,
            previous_cert=previous_cert,
            proof=proof,
            wg_public_key=wg_public_key,
        )

        redeem_setup_token_body.additional_properties = d
        return redeem_setup_token_body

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
