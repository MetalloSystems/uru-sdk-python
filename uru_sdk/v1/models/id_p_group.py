from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="IdPGroup")


@_attrs_define
class IdPGroup:
    """
    Attributes:
        created_at (str | Unset): When Uru first saw the group.
        display_name (str | Unset): A name an administrator gave the group. Empty until one is given.
        external_id (str | Unset): The group exactly as the provider names it at sign-in: a directory group's DN, or an
            Entra ID group's object ID.
        id (str | Unset): The group's UUID in Uru.
        identity_provider_id (str | Unset): The identity provider that reports the group.
        member_count (int | Unset): How many users the provider last reported in the group.
        provider_name (str | Unset): The name the provider gives the group over SCIM provisioning. Empty for a group it
            has not provisioned.
    """

    created_at: str | Unset = UNSET
    display_name: str | Unset = UNSET
    external_id: str | Unset = UNSET
    id: str | Unset = UNSET
    identity_provider_id: str | Unset = UNSET
    member_count: int | Unset = UNSET
    provider_name: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        created_at = self.created_at

        display_name = self.display_name

        external_id = self.external_id

        id = self.id

        identity_provider_id = self.identity_provider_id

        member_count = self.member_count

        provider_name = self.provider_name

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if created_at is not UNSET:
            field_dict["created_at"] = created_at
        if display_name is not UNSET:
            field_dict["display_name"] = display_name
        if external_id is not UNSET:
            field_dict["external_id"] = external_id
        if id is not UNSET:
            field_dict["id"] = id
        if identity_provider_id is not UNSET:
            field_dict["identity_provider_id"] = identity_provider_id
        if member_count is not UNSET:
            field_dict["member_count"] = member_count
        if provider_name is not UNSET:
            field_dict["provider_name"] = provider_name

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        created_at = d.pop("created_at", UNSET)

        display_name = d.pop("display_name", UNSET)

        external_id = d.pop("external_id", UNSET)

        id = d.pop("id", UNSET)

        identity_provider_id = d.pop("identity_provider_id", UNSET)

        member_count = d.pop("member_count", UNSET)

        provider_name = d.pop("provider_name", UNSET)

        id_p_group = cls(
            created_at=created_at,
            display_name=display_name,
            external_id=external_id,
            id=id,
            identity_provider_id=identity_provider_id,
            member_count=member_count,
            provider_name=provider_name,
        )

        id_p_group.additional_properties = d
        return id_p_group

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
