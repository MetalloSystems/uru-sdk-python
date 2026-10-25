from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="VPNProposal")


@_attrs_define
class VPNProposal:
    """Each a proposal, a list of acceptable algorithms: ike for the IKE security association (the control channel) and esp
    for the data tunnel. On a request, an omitted ike defaults to AES-256 (GCM first), SHA-256 or SHA-384, and the
    ecp256 or modp2048 groups, and an omitted esp to AES-256 (GCM first), SHA-256, and PFS with ecp256 or modp2048.

        Attributes:
            dh_groups (list[str] | Unset): Lists Diffie-Hellman groups: modp2048, modp3072, modp4096, ecp256, ecp384, ecp521
                or curve25519. Required for IKE. For ESP it is the PFS groups, and empty turns PFS off.
            encryption (list[str] | Unset): Lists encryption algorithms: aes128, aes192, aes256, aes128gcm16, aes192gcm16,
                aes256gcm16 or chacha20poly1305. At least one is required.
            integrity (list[str] | Unset): Lists integrity algorithms: sha256, sha384 or sha512. Required when any
                encryption algorithm is not an AEAD one (gcm or chacha20poly1305).
    """

    dh_groups: list[str] | Unset = UNSET
    encryption: list[str] | Unset = UNSET
    integrity: list[str] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        dh_groups: list[str] | Unset = UNSET
        if not isinstance(self.dh_groups, Unset):
            dh_groups = self.dh_groups

        encryption: list[str] | Unset = UNSET
        if not isinstance(self.encryption, Unset):
            encryption = self.encryption

        integrity: list[str] | Unset = UNSET
        if not isinstance(self.integrity, Unset):
            integrity = self.integrity

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if dh_groups is not UNSET:
            field_dict["dh_groups"] = dh_groups
        if encryption is not UNSET:
            field_dict["encryption"] = encryption
        if integrity is not UNSET:
            field_dict["integrity"] = integrity

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        dh_groups = cast(list[str], d.pop("dh_groups", UNSET))

        encryption = cast(list[str], d.pop("encryption", UNSET))

        integrity = cast(list[str], d.pop("integrity", UNSET))

        vpn_proposal = cls(
            dh_groups=dh_groups,
            encryption=encryption,
            integrity=integrity,
        )

        vpn_proposal.additional_properties = d
        return vpn_proposal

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
