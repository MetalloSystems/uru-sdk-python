from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="IdentityProviderConfig")


@_attrs_define
class IdentityProviderConfig:
    """Holds the settings that depend on provider_type.

    Attributes:
        hosted_domain (str | Unset): Limits sign-in to one Google Workspace domain. Only used by google_workspace. Empty
            means no limit.
        issuer (str | Unset): The provider's OpenID Connect issuer URL. Required for okta, keycloak and generic_oidc.
        tenant (str | Unset): The Microsoft tenant to sign in against, such as a tenant ID or domain. Required for
            entra_id.
    """

    hosted_domain: str | Unset = UNSET
    issuer: str | Unset = UNSET
    tenant: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        hosted_domain = self.hosted_domain

        issuer = self.issuer

        tenant = self.tenant

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if hosted_domain is not UNSET:
            field_dict["hosted_domain"] = hosted_domain
        if issuer is not UNSET:
            field_dict["issuer"] = issuer
        if tenant is not UNSET:
            field_dict["tenant"] = tenant

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        hosted_domain = d.pop("hosted_domain", UNSET)

        issuer = d.pop("issuer", UNSET)

        tenant = d.pop("tenant", UNSET)

        identity_provider_config = cls(
            hosted_domain=hosted_domain,
            issuer=issuer,
            tenant=tenant,
        )

        identity_provider_config.additional_properties = d
        return identity_provider_config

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
