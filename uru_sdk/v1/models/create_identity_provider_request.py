from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.create_identity_provider_request_provider_type import CreateIdentityProviderRequestProviderType
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.identity_provider_config_request import IdentityProviderConfigRequest


T = TypeVar("T", bound="CreateIdentityProviderRequest")


@_attrs_define
class CreateIdentityProviderRequest:
    """
    Attributes:
        name (str): The provider's display name, 1 to 100 characters.
        provider_type (CreateIdentityProviderRequestProviderType): The kind of provider: okta, google_workspace,
            entra_id, keycloak, generic_oidc, ldap or active_directory. It cannot be changed later.
        client_id (str | Unset): The OIDC client id registered for this deployment at the provider. Required for every
            type but ldap and active_directory.
        client_secret (str | Unset): The OIDC client secret for client_id, required with it. For ldap and
            active_directory, the bind password, required with config.bind_dn. It is stored encrypted and never returned.
        config (IdentityProviderConfigRequest | Unset): Holds the settings that depend on the provider type: issuer and
            groups_claim, tenant, hosted_domain or the directory settings.
    """

    name: str
    provider_type: CreateIdentityProviderRequestProviderType
    client_id: str | Unset = UNSET
    client_secret: str | Unset = UNSET
    config: IdentityProviderConfigRequest | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        provider_type = self.provider_type.value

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
                "provider_type": provider_type,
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

        provider_type = CreateIdentityProviderRequestProviderType(d.pop("provider_type"))

        client_id = d.pop("client_id", UNSET)

        client_secret = d.pop("client_secret", UNSET)

        _config = d.pop("config", UNSET)
        config: IdentityProviderConfigRequest | Unset
        if isinstance(_config, Unset):
            config = UNSET
        else:
            config = IdentityProviderConfigRequest.from_dict(_config)

        create_identity_provider_request = cls(
            name=name,
            provider_type=provider_type,
            client_id=client_id,
            client_secret=client_secret,
            config=config,
        )

        create_identity_provider_request.additional_properties = d
        return create_identity_provider_request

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
