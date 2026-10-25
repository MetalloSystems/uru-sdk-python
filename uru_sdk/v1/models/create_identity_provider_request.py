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
        client_id (str): The OIDC client id registered for this deployment at the provider.
        client_secret (str): The OIDC client secret for client_id. It is stored encrypted and never returned.
        name (str): The provider's display name, 1 to 100 characters.
        provider_type (CreateIdentityProviderRequestProviderType): The kind of provider: okta, google_workspace,
            entra_id, keycloak or generic_oidc. It cannot be changed later.
        config (IdentityProviderConfigRequest | Unset): Holds the settings that depend on the provider type: issuer,
            tenant or hosted_domain.
    """

    client_id: str
    client_secret: str
    name: str
    provider_type: CreateIdentityProviderRequestProviderType
    config: IdentityProviderConfigRequest | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        client_id = self.client_id

        client_secret = self.client_secret

        name = self.name

        provider_type = self.provider_type.value

        config: dict[str, Any] | Unset = UNSET
        if not isinstance(self.config, Unset):
            config = self.config.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "client_id": client_id,
                "client_secret": client_secret,
                "name": name,
                "provider_type": provider_type,
            }
        )
        if config is not UNSET:
            field_dict["config"] = config

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.identity_provider_config_request import IdentityProviderConfigRequest

        d = dict(src_dict)
        client_id = d.pop("client_id")

        client_secret = d.pop("client_secret")

        name = d.pop("name")

        provider_type = CreateIdentityProviderRequestProviderType(d.pop("provider_type"))

        _config = d.pop("config", UNSET)
        config: IdentityProviderConfigRequest | Unset
        if isinstance(_config, Unset):
            config = UNSET
        else:
            config = IdentityProviderConfigRequest.from_dict(_config)

        create_identity_provider_request = cls(
            client_id=client_id,
            client_secret=client_secret,
            name=name,
            provider_type=provider_type,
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
