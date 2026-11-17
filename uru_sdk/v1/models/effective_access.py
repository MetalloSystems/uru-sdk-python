from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.effective_access_source import EffectiveAccessSource
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.named_ref import NamedRef
    from ..models.object_ref import ObjectRef


T = TypeVar("T", bound="EffectiveAccess")


@_attrs_define
class EffectiveAccess:
    """
    Attributes:
        decided_at (ObjectRef | Unset): The object whose permissions decide: the object itself, else the nearest object
            above it carrying any of the principal's permissions, else the fleet. Absent for fleet_admin and none.
        groups (list[NamedRef] | Unset): The groups those came from, empty unless source is group.
        object_ (ObjectRef | Unset): The object whose permissions decide: the object itself, else the nearest object
            above it carrying any of the principal's permissions, else the fleet. Absent for fleet_admin and none.
        privileges (list[str] | Unset): Every privilege the principal holds on the object, sorted.
        roles (list[NamedRef] | Unset): The roles the deciding permissions give.
        source (EffectiveAccessSource | Unset): fleet_admin when the principal is a Fleet Admin (its own or through a
            group), which passes every check. own when its own permissions on decided_at decide, group when its groups' do
            there (their roles add up), none when nothing gives it any access.
    """

    decided_at: ObjectRef | Unset = UNSET
    groups: list[NamedRef] | Unset = UNSET
    object_: ObjectRef | Unset = UNSET
    privileges: list[str] | Unset = UNSET
    roles: list[NamedRef] | Unset = UNSET
    source: EffectiveAccessSource | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        decided_at: dict[str, Any] | Unset = UNSET
        if not isinstance(self.decided_at, Unset):
            decided_at = self.decided_at.to_dict()

        groups: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.groups, Unset):
            groups = []
            for groups_item_data in self.groups:
                groups_item = groups_item_data.to_dict()
                groups.append(groups_item)

        object_: dict[str, Any] | Unset = UNSET
        if not isinstance(self.object_, Unset):
            object_ = self.object_.to_dict()

        privileges: list[str] | Unset = UNSET
        if not isinstance(self.privileges, Unset):
            privileges = self.privileges

        roles: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.roles, Unset):
            roles = []
            for roles_item_data in self.roles:
                roles_item = roles_item_data.to_dict()
                roles.append(roles_item)

        source: str | Unset = UNSET
        if not isinstance(self.source, Unset):
            source = self.source.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if decided_at is not UNSET:
            field_dict["decided_at"] = decided_at
        if groups is not UNSET:
            field_dict["groups"] = groups
        if object_ is not UNSET:
            field_dict["object"] = object_
        if privileges is not UNSET:
            field_dict["privileges"] = privileges
        if roles is not UNSET:
            field_dict["roles"] = roles
        if source is not UNSET:
            field_dict["source"] = source

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.named_ref import NamedRef
        from ..models.object_ref import ObjectRef

        d = dict(src_dict)
        _decided_at = d.pop("decided_at", UNSET)
        decided_at: ObjectRef | Unset
        if isinstance(_decided_at, Unset):
            decided_at = UNSET
        else:
            decided_at = ObjectRef.from_dict(_decided_at)

        _groups = d.pop("groups", UNSET)
        groups: list[NamedRef] | Unset = UNSET
        if _groups is not UNSET:
            groups = []
            for groups_item_data in _groups:
                groups_item = NamedRef.from_dict(groups_item_data)

                groups.append(groups_item)

        _object_ = d.pop("object", UNSET)
        object_: ObjectRef | Unset
        if isinstance(_object_, Unset):
            object_ = UNSET
        else:
            object_ = ObjectRef.from_dict(_object_)

        privileges = cast(list[str], d.pop("privileges", UNSET))

        _roles = d.pop("roles", UNSET)
        roles: list[NamedRef] | Unset = UNSET
        if _roles is not UNSET:
            roles = []
            for roles_item_data in _roles:
                roles_item = NamedRef.from_dict(roles_item_data)

                roles.append(roles_item)

        _source = d.pop("source", UNSET)
        source: EffectiveAccessSource | Unset
        if isinstance(_source, Unset):
            source = UNSET
        else:
            source = EffectiveAccessSource(_source)

        effective_access = cls(
            decided_at=decided_at,
            groups=groups,
            object_=object_,
            privileges=privileges,
            roles=roles,
            source=source,
        )

        effective_access.additional_properties = d
        return effective_access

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
