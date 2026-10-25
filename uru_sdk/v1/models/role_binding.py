from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.role_binding_role import RoleBindingRole
from ..models.role_binding_scope_kind import RoleBindingScopeKind
from ..types import UNSET, Unset

T = TypeVar("T", bound="RoleBinding")


@_attrs_define
class RoleBinding:
    """
    Attributes:
        role (RoleBindingRole | Unset): The name of the role, as GET /roles lists it. fleet_admin binds at fleet scope,
            cluster_admin at cluster scope, operator and viewer at cluster or folder scope.
        scope_id (str | Unset): The UUID of the cluster or folder. Null for fleet scope.
        scope_kind (RoleBindingScopeKind | Unset): Where the role applies: fleet (everywhere), cluster (one cluster) or
            folder (one folder and the folders below it).
    """

    role: RoleBindingRole | Unset = UNSET
    scope_id: str | Unset = UNSET
    scope_kind: RoleBindingScopeKind | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        role: str | Unset = UNSET
        if not isinstance(self.role, Unset):
            role = self.role.value

        scope_id = self.scope_id

        scope_kind: str | Unset = UNSET
        if not isinstance(self.scope_kind, Unset):
            scope_kind = self.scope_kind.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if role is not UNSET:
            field_dict["role"] = role
        if scope_id is not UNSET:
            field_dict["scope_id"] = scope_id
        if scope_kind is not UNSET:
            field_dict["scope_kind"] = scope_kind

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _role = d.pop("role", UNSET)
        role: RoleBindingRole | Unset
        if isinstance(_role, Unset):
            role = UNSET
        else:
            role = RoleBindingRole(_role)

        scope_id = d.pop("scope_id", UNSET)

        _scope_kind = d.pop("scope_kind", UNSET)
        scope_kind: RoleBindingScopeKind | Unset
        if isinstance(_scope_kind, Unset):
            scope_kind = UNSET
        else:
            scope_kind = RoleBindingScopeKind(_scope_kind)

        role_binding = cls(
            role=role,
            scope_id=scope_id,
            scope_kind=scope_kind,
        )

        role_binding.additional_properties = d
        return role_binding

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
