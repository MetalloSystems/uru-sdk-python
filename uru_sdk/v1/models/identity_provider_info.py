from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.identity_provider_info_provider_type import IdentityProviderInfoProviderType
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.identity_provider_config import IdentityProviderConfig


T = TypeVar("T", bound="IdentityProviderInfo")


@_attrs_define
class IdentityProviderInfo:
    """
    Attributes:
        client_id (str | Unset): The OAuth client ID registered at the provider.
        config (IdentityProviderConfig | Unset): Holds the settings that depend on provider_type.
        created_at (str | Unset): When the provider was created.
        enabled (bool | Unset): True while users can sign in through the provider. A new provider starts disabled.
        id (str | Unset): The provider's UUID.
        name (str | Unset): The provider's unique name, shown on the sign-in page.
        provider_type (IdentityProviderInfoProviderType | Unset): The kind of provider.
        updated_at (str | Unset): When the provider was last changed or enabled or disabled.
        user_count (int | Unset): The number of users that belong to this provider.
    """

    client_id: str | Unset = UNSET
    config: IdentityProviderConfig | Unset = UNSET
    created_at: str | Unset = UNSET
    enabled: bool | Unset = UNSET
    id: str | Unset = UNSET
    name: str | Unset = UNSET
    provider_type: IdentityProviderInfoProviderType | Unset = UNSET
    updated_at: str | Unset = UNSET
    user_count: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        client_id = self.client_id

        config: dict[str, Any] | Unset = UNSET
        if not isinstance(self.config, Unset):
            config = self.config.to_dict()

        created_at = self.created_at

        enabled = self.enabled

        id = self.id

        name = self.name

        provider_type: str | Unset = UNSET
        if not isinstance(self.provider_type, Unset):
            provider_type = self.provider_type.value

        updated_at = self.updated_at

        user_count = self.user_count

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if client_id is not UNSET:
            field_dict["client_id"] = client_id
        if config is not UNSET:
            field_dict["config"] = config
        if created_at is not UNSET:
            field_dict["created_at"] = created_at
        if enabled is not UNSET:
            field_dict["enabled"] = enabled
        if id is not UNSET:
            field_dict["id"] = id
        if name is not UNSET:
            field_dict["name"] = name
        if provider_type is not UNSET:
            field_dict["provider_type"] = provider_type
        if updated_at is not UNSET:
            field_dict["updated_at"] = updated_at
        if user_count is not UNSET:
            field_dict["user_count"] = user_count

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.identity_provider_config import IdentityProviderConfig

        d = dict(src_dict)
        client_id = d.pop("client_id", UNSET)

        _config = d.pop("config", UNSET)
        config: IdentityProviderConfig | Unset
        if isinstance(_config, Unset):
            config = UNSET
        else:
            config = IdentityProviderConfig.from_dict(_config)

        created_at = d.pop("created_at", UNSET)

        enabled = d.pop("enabled", UNSET)

        id = d.pop("id", UNSET)

        name = d.pop("name", UNSET)

        _provider_type = d.pop("provider_type", UNSET)
        provider_type: IdentityProviderInfoProviderType | Unset
        if isinstance(_provider_type, Unset):
            provider_type = UNSET
        else:
            provider_type = IdentityProviderInfoProviderType(_provider_type)

        updated_at = d.pop("updated_at", UNSET)

        user_count = d.pop("user_count", UNSET)

        identity_provider_info = cls(
            client_id=client_id,
            config=config,
            created_at=created_at,
            enabled=enabled,
            id=id,
            name=name,
            provider_type=provider_type,
            updated_at=updated_at,
            user_count=user_count,
        )

        identity_provider_info.additional_properties = d
        return identity_provider_info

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
