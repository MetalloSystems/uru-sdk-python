from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.permission import Permission


T = TypeVar("T", bound="MyPermissions")


@_attrs_define
class MyPermissions:
    """
    Attributes:
        fleet_admin (bool | Unset): True for a Fleet Admin, its own or through a group, which passes every check.
        label (str | Unset): What the UI calls it: Fleet Admin, Fleet Read Only, No access or the number of permissions.
        permissions (list[Permission] | Unset): The caller's permissions: its own, then those of each identity provider
            group it is in (principal.kind group), while the provider is enabled.
    """

    fleet_admin: bool | Unset = UNSET
    label: str | Unset = UNSET
    permissions: list[Permission] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        fleet_admin = self.fleet_admin

        label = self.label

        permissions: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.permissions, Unset):
            permissions = []
            for permissions_item_data in self.permissions:
                permissions_item = permissions_item_data.to_dict()
                permissions.append(permissions_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if fleet_admin is not UNSET:
            field_dict["fleet_admin"] = fleet_admin
        if label is not UNSET:
            field_dict["label"] = label
        if permissions is not UNSET:
            field_dict["permissions"] = permissions

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.permission import Permission

        d = dict(src_dict)
        fleet_admin = d.pop("fleet_admin", UNSET)

        label = d.pop("label", UNSET)

        _permissions = d.pop("permissions", UNSET)
        permissions: list[Permission] | Unset = UNSET
        if _permissions is not UNSET:
            permissions = []
            for permissions_item_data in _permissions:
                permissions_item = Permission.from_dict(permissions_item_data)

                permissions.append(permissions_item)

        my_permissions = cls(
            fleet_admin=fleet_admin,
            label=label,
            permissions=permissions,
        )

        my_permissions.additional_properties = d
        return my_permissions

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
