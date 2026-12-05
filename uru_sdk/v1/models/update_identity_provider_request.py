from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.identity_provider_config_request import IdentityProviderConfigRequest


T = TypeVar("T", bound="UpdateIdentityProviderRequest")


@_attrs_define
class UpdateIdentityProviderRequest:
    """
    Attributes:
        name (str): The provider's new display name, 1 to 100 characters.
        client_id (str | Unset): The OIDC client id registered for this deployment at the provider. Required for every
            type but ldap and active_directory.
        client_secret (str | Unset): The new OIDC client secret, or bind password for ldap and active_directory. Empty
            keeps the stored one, except when config.issuer, config.host, config.security, config.insecure_skip_verify or
            config.ca_cert changes, which needs it again (422 without). It is never returned.
        config (IdentityProviderConfigRequest | Unset): Holds the settings that depend on the provider type: issuer and
            groups_claim, tenant, hosted_domain or the directory settings.
    """

    name: str
    client_id: str | Unset = UNSET
    client_secret: str | Unset = UNSET
    config: IdentityProviderConfigRequest | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        client_id = self.client_id

        client_secret = self.client_secret

        config: dict[str, Any] | Unset = UNSET
        if not isinstance(self.config, Unset):
            config = self.config.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "name": name,
            }
        )
        if client_id is not UNSET:
            field_dict["client_id"] = client_id
        if client_secret is not UNSET:
            field_dict["client_secret"] = client_secret
        if config is not UNSET:
            field_dict["config"] = config

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.identity_provider_config_request import IdentityProviderConfigRequest

        d = dict(src_dict)
        name = d.pop("name")

        client_id = d.pop("client_id", UNSET)

        client_secret = d.pop("client_secret", UNSET)

        _config = d.pop("config", UNSET)
        config: IdentityProviderConfigRequest | Unset
        if isinstance(_config, Unset):
            config = UNSET
        else:
            config = IdentityProviderConfigRequest.from_dict(_config)

        update_identity_provider_request = cls(
            name=name,
            client_id=client_id,
            client_secret=client_secret,
            config=config,
        )

        update_identity_provider_request.additional_properties = d
        return update_identity_provider_request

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
