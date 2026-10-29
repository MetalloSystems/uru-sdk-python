from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="StorageEndpointWebIdentity")


@_attrs_define
class StorageEndpointWebIdentity:
    """What the store's trust policy for the role must accept, in web_identity mode only.

    Attributes:
        audience (str | Unset): The token's audience, the client id the store's identity provider is configured with.
        issuer (str | Unset): The token's issuer. The store fetches its signing keys from <issuer>/.well-known/openid-
            configuration, so it must reach this URL.
        subject (str | Unset): The token's subject: uru:<deployment id>:storage-endpoint/<endpoint id>. A trust policy
            can match one endpoint, or with a wildcard every endpoint of the deployment.
    """

    audience: str | Unset = UNSET
    issuer: str | Unset = UNSET
    subject: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        audience = self.audience

        issuer = self.issuer

        subject = self.subject

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if audience is not UNSET:
            field_dict["audience"] = audience
        if issuer is not UNSET:
            field_dict["issuer"] = issuer
        if subject is not UNSET:
            field_dict["subject"] = subject

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        audience = d.pop("audience", UNSET)

        issuer = d.pop("issuer", UNSET)

        subject = d.pop("subject", UNSET)

        storage_endpoint_web_identity = cls(
            audience=audience,
            issuer=issuer,
            subject=subject,
        )

        storage_endpoint_web_identity.additional_properties = d
        return storage_endpoint_web_identity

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
