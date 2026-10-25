from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.role_binding_body_role import RoleBindingBodyRole
from ..models.role_binding_body_scope_kind import RoleBindingBodyScopeKind
from ..types import UNSET, Unset

T = TypeVar("T", bound="RoleBindingBody")


@_attrs_define
class RoleBindingBody:
    """
    Attributes:
        role (RoleBindingBodyRole): The role granted: fleet_admin (everything, including users and identity providers),
            cluster_admin (everything within a cluster), operator (day-to-day VM work) or viewer (read-only). fleet_admin
            needs the fleet scope.
        scope_kind (RoleBindingBodyScopeKind): Where the role applies: fleet (the whole deployment), cluster or folder.
        scope_id (str | Unset): The UUID of the cluster or folder the role applies to. It must be null for the fleet
            scope.
    """

    role: RoleBindingBodyRole
    scope_kind: RoleBindingBodyScopeKind
    scope_id: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        role = self.role.value

        scope_kind = self.scope_kind.value

        scope_id = self.scope_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "role": role,
                "scope_kind": scope_kind,
            }
        )
        if scope_id is not UNSET:
            field_dict["scope_id"] = scope_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        role = RoleBindingBodyRole(d.pop("role"))

        scope_kind = RoleBindingBodyScopeKind(d.pop("scope_kind"))

        scope_id = d.pop("scope_id", UNSET)

        role_binding_body = cls(
            role=role,
            scope_kind=scope_kind,
            scope_id=scope_id,
        )

        role_binding_body.additional_properties = d
        return role_binding_body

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
