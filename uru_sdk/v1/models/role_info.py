from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.role_info_scope_kinds_item import RoleInfoScopeKindsItem
from ..types import UNSET, Unset

T = TypeVar("T", bound="RoleInfo")


@_attrs_define
class RoleInfo:
    """
    Attributes:
        description (str | Unset): What the role allows.
        display_name (str | Unset): The role's name for people.
        fleet_only (bool | Unset): True for the role that holds the privileges only the fleet scope has, such as user
            management.
        name (str | Unset): The role's identifier, as a binding names it.
        privileges (list[str] | Unset): The privileges the role grants, such as vm.read.
        scope_kinds (list[RoleInfoScopeKindsItem] | Unset): The scopes a binding of this role can be made at, which the
            database enforces: fleet, cluster or folder.
    """

    description: str | Unset = UNSET
    display_name: str | Unset = UNSET
    fleet_only: bool | Unset = UNSET
    name: str | Unset = UNSET
    privileges: list[str] | Unset = UNSET
    scope_kinds: list[RoleInfoScopeKindsItem] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        description = self.description

        display_name = self.display_name

        fleet_only = self.fleet_only

        name = self.name

        privileges: list[str] | Unset = UNSET
        if not isinstance(self.privileges, Unset):
            privileges = self.privileges

        scope_kinds: list[str] | Unset = UNSET
        if not isinstance(self.scope_kinds, Unset):
            scope_kinds = []
            for scope_kinds_item_data in self.scope_kinds:
                scope_kinds_item = scope_kinds_item_data.value
                scope_kinds.append(scope_kinds_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if description is not UNSET:
            field_dict["description"] = description
        if display_name is not UNSET:
            field_dict["display_name"] = display_name
        if fleet_only is not UNSET:
            field_dict["fleet_only"] = fleet_only
        if name is not UNSET:
            field_dict["name"] = name
        if privileges is not UNSET:
            field_dict["privileges"] = privileges
        if scope_kinds is not UNSET:
            field_dict["scope_kinds"] = scope_kinds

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        description = d.pop("description", UNSET)

        display_name = d.pop("display_name", UNSET)

        fleet_only = d.pop("fleet_only", UNSET)

        name = d.pop("name", UNSET)

        privileges = cast(list[str], d.pop("privileges", UNSET))

        _scope_kinds = d.pop("scope_kinds", UNSET)
        scope_kinds: list[RoleInfoScopeKindsItem] | Unset = UNSET
        if _scope_kinds is not UNSET:
            scope_kinds = []
            for scope_kinds_item_data in _scope_kinds:
                scope_kinds_item = RoleInfoScopeKindsItem(scope_kinds_item_data)

                scope_kinds.append(scope_kinds_item)

        role_info = cls(
            description=description,
            display_name=display_name,
            fleet_only=fleet_only,
            name=name,
            privileges=privileges,
            scope_kinds=scope_kinds,
        )

        role_info.additional_properties = d
        return role_info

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
