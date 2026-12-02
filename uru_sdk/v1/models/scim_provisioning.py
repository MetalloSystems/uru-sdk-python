from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.scim_token import SCIMToken


T = TypeVar("T", bound="SCIMProvisioning")


@_attrs_define
class SCIMProvisioning:
    """
    Attributes:
        enabled (bool | Unset): True while the provider may provision over SCIM.
        tokens (list[SCIMToken] | Unset): The provisioning tokens that work, oldest first, without the tokens
            themselves.
        url (str | Unset): The SCIM base URL to give the provider.
    """

    enabled: bool | Unset = UNSET
    tokens: list[SCIMToken] | Unset = UNSET
    url: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        enabled = self.enabled

        tokens: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.tokens, Unset):
            tokens = []
            for tokens_item_data in self.tokens:
                tokens_item = tokens_item_data.to_dict()
                tokens.append(tokens_item)

        url = self.url

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if enabled is not UNSET:
            field_dict["enabled"] = enabled
        if tokens is not UNSET:
            field_dict["tokens"] = tokens
        if url is not UNSET:
            field_dict["url"] = url

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.scim_token import SCIMToken

        d = dict(src_dict)
        enabled = d.pop("enabled", UNSET)

        _tokens = d.pop("tokens", UNSET)
        tokens: list[SCIMToken] | Unset = UNSET
        if _tokens is not UNSET:
            tokens = []
            for tokens_item_data in _tokens:
                tokens_item = SCIMToken.from_dict(tokens_item_data)

                tokens.append(tokens_item)

        url = d.pop("url", UNSET)

        scim_provisioning = cls(
            enabled=enabled,
            tokens=tokens,
            url=url,
        )

        scim_provisioning.additional_properties = d
        return scim_provisioning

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
