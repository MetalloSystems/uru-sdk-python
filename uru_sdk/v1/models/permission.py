from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.permission_object_kind import PermissionObjectKind
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.permission_principal import PermissionPrincipal


T = TypeVar("T", bound="Permission")


@_attrs_define
class Permission:
    """
    Attributes:
        created_at (str | Unset): When it was given.
        id (str | Unset): The permission's UUID.
        object_id (str | Unset): The UUID of the object it is placed on. 00000000-0000-0000-0000-000000000000 is the
            whole fleet.
        object_kind (PermissionObjectKind | Unset): The kind of that object.
        object_name (str | Unset): The object's name: a node's host name, a reserved IP's address, a VPN gateway's
            router's name. Empty for the fleet.
        principal (PermissionPrincipal | Unset): Who holds it.
        principal_name (str | Unset): The principal's name: a user's email, a service account's name, a group's display
            name, else its external ID.
        propagate (bool | Unset): True when the role also applies to everything below the object.
        role_id (str | Unset): The UUID of the role it gives.
        role_name (str | Unset): The role's name.
        role_updated_at (str | Unset): When the role it gives last changed, its privileges included: an edit to the role
            changes what the permission grants though the permission itself is unchanged.
        updated_at (str | Unset): When it last changed.
    """

    created_at: str | Unset = UNSET
    id: str | Unset = UNSET
    object_id: str | Unset = UNSET
    object_kind: PermissionObjectKind | Unset = UNSET
    object_name: str | Unset = UNSET
    principal: PermissionPrincipal | Unset = UNSET
    principal_name: str | Unset = UNSET
    propagate: bool | Unset = UNSET
    role_id: str | Unset = UNSET
    role_name: str | Unset = UNSET
    role_updated_at: str | Unset = UNSET
    updated_at: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        created_at = self.created_at

        id = self.id

        object_id = self.object_id

        object_kind: str | Unset = UNSET
        if not isinstance(self.object_kind, Unset):
            object_kind = self.object_kind.value

        object_name = self.object_name

        principal: dict[str, Any] | Unset = UNSET
        if not isinstance(self.principal, Unset):
            principal = self.principal.to_dict()

        principal_name = self.principal_name

        propagate = self.propagate

        role_id = self.role_id

        role_name = self.role_name

        role_updated_at = self.role_updated_at

        updated_at = self.updated_at

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if created_at is not UNSET:
            field_dict["created_at"] = created_at
        if id is not UNSET:
            field_dict["id"] = id
        if object_id is not UNSET:
            field_dict["object_id"] = object_id
        if object_kind is not UNSET:
            field_dict["object_kind"] = object_kind
        if object_name is not UNSET:
            field_dict["object_name"] = object_name
        if principal is not UNSET:
            field_dict["principal"] = principal
        if principal_name is not UNSET:
            field_dict["principal_name"] = principal_name
        if propagate is not UNSET:
            field_dict["propagate"] = propagate
        if role_id is not UNSET:
            field_dict["role_id"] = role_id
        if role_name is not UNSET:
            field_dict["role_name"] = role_name
        if role_updated_at is not UNSET:
            field_dict["role_updated_at"] = role_updated_at
        if updated_at is not UNSET:
            field_dict["updated_at"] = updated_at

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.permission_principal import PermissionPrincipal

        d = dict(src_dict)
        created_at = d.pop("created_at", UNSET)

        id = d.pop("id", UNSET)

        object_id = d.pop("object_id", UNSET)

        _object_kind = d.pop("object_kind", UNSET)
        object_kind: PermissionObjectKind | Unset
        if isinstance(_object_kind, Unset):
            object_kind = UNSET
        else:
            object_kind = PermissionObjectKind(_object_kind)

        object_name = d.pop("object_name", UNSET)

        _principal = d.pop("principal", UNSET)
        principal: PermissionPrincipal | Unset
        if isinstance(_principal, Unset):
            principal = UNSET
        else:
            principal = PermissionPrincipal.from_dict(_principal)

        principal_name = d.pop("principal_name", UNSET)

        propagate = d.pop("propagate", UNSET)

        role_id = d.pop("role_id", UNSET)

        role_name = d.pop("role_name", UNSET)

        role_updated_at = d.pop("role_updated_at", UNSET)

        updated_at = d.pop("updated_at", UNSET)

        permission = cls(
            created_at=created_at,
            id=id,
            object_id=object_id,
            object_kind=object_kind,
            object_name=object_name,
            principal=principal,
            principal_name=principal_name,
            propagate=propagate,
            role_id=role_id,
            role_name=role_name,
            role_updated_at=role_updated_at,
            updated_at=updated_at,
        )

        permission.additional_properties = d
        return permission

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
