from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.role_builtin import RoleBuiltin
from ..types import UNSET, Unset

T = TypeVar("T", bound="Role")


@_attrs_define
class Role:
    """
    Attributes:
        builtin (RoleBuiltin | Unset): Set for the two built-in roles, which cannot be changed: fleet_admin holds every
            privilege, fleet_read_only every read one, including privileges added later. Empty for a custom role.
        created_at (str | Unset): When the role was created.
        description (str | Unset): What the role is for.
        id (str | Unset): The role's UUID.
        name (str | Unset): The role's name, unique.
        other_permissions (bool | Unset): True when permissions the caller may not read give the role too. They are
            never counted.
        permissions (int | Unset): How many permissions give the role that the caller reads.
        privileges (list[str] | Unset): The privileges the role gives, sorted. An empty list is a No Access role.
        updated_at (str | Unset): When the role was last changed.
    """

    builtin: RoleBuiltin | Unset = UNSET
    created_at: str | Unset = UNSET
    description: str | Unset = UNSET
    id: str | Unset = UNSET
    name: str | Unset = UNSET
    other_permissions: bool | Unset = UNSET
    permissions: int | Unset = UNSET
    privileges: list[str] | Unset = UNSET
    updated_at: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        builtin: str | Unset = UNSET
        if not isinstance(self.builtin, Unset):
            builtin = self.builtin.value

        created_at = self.created_at

        description = self.description

        id = self.id

        name = self.name

        other_permissions = self.other_permissions

        permissions = self.permissions

        privileges: list[str] | Unset = UNSET
        if not isinstance(self.privileges, Unset):
            privileges = self.privileges

        updated_at = self.updated_at

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if builtin is not UNSET:
            field_dict["builtin"] = builtin
        if created_at is not UNSET:
            field_dict["created_at"] = created_at
        if description is not UNSET:
            field_dict["description"] = description
        if id is not UNSET:
            field_dict["id"] = id
        if name is not UNSET:
            field_dict["name"] = name
        if other_permissions is not UNSET:
            field_dict["other_permissions"] = other_permissions
        if permissions is not UNSET:
            field_dict["permissions"] = permissions
        if privileges is not UNSET:
            field_dict["privileges"] = privileges
        if updated_at is not UNSET:
            field_dict["updated_at"] = updated_at

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _builtin = d.pop("builtin", UNSET)
        builtin: RoleBuiltin | Unset
        if isinstance(_builtin, Unset):
            builtin = UNSET
        else:
            builtin = RoleBuiltin(_builtin)

        created_at = d.pop("created_at", UNSET)

        description = d.pop("description", UNSET)

        id = d.pop("id", UNSET)

        name = d.pop("name", UNSET)

        other_permissions = d.pop("other_permissions", UNSET)

        permissions = d.pop("permissions", UNSET)

        privileges = cast(list[str], d.pop("privileges", UNSET))

        updated_at = d.pop("updated_at", UNSET)

        role = cls(
            builtin=builtin,
            created_at=created_at,
            description=description,
            id=id,
            name=name,
            other_permissions=other_permissions,
            permissions=permissions,
            privileges=privileges,
            updated_at=updated_at,
        )

        role.additional_properties = d
        return role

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
