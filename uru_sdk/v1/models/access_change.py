from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.access_change_effect import AccessChangeEffect
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.object_ref import ObjectRef
    from ..models.permission_principal import PermissionPrincipal


T = TypeVar("T", bound="AccessChange")


@_attrs_define
class AccessChange:
    """
    Attributes:
        effect (AccessChangeEffect | Unset): gains (none before), loses (none after), widens (more privileges), narrows
            (fewer) or changes (some of each).
        member_count (int | Unset): For a group, how many of its members' access changes this way. 0 for a user or
            service account, and when via_hidden.
        name (str | Unset): The principal's name: a user's email, a service account's name, a group's display name.
            Empty when via_hidden.
        other_resources (bool | Unset): True when it changes access this way to resources the caller may not read too.
            They are never counted or named.
        principal (PermissionPrincipal | Unset): Who holds it.
        refused (bool | Unset): True for the change the move is refused over.
        resource_count (int | Unset): How many resources the caller reads it changes this way.
        resources (list[ObjectRef] | Unset): Those resources, the first 100.
        roles_after (list[str] | Unset): The roles that decide after it, empty for none and when via_hidden.
        roles_before (list[str] | Unset): The roles that decided before the move, empty for none and when via_hidden.
        via (str | Unset): The name of the object whose permissions decide after the move, or decided before it for
            access lost. Empty for the fleet, and when via_hidden.
        via_hidden (bool | Unset): True when the caller may not read the object whose permissions decide, which via then
            leaves unnamed, with who holds the permission there and its roles.
    """

    effect: AccessChangeEffect | Unset = UNSET
    member_count: int | Unset = UNSET
    name: str | Unset = UNSET
    other_resources: bool | Unset = UNSET
    principal: PermissionPrincipal | Unset = UNSET
    refused: bool | Unset = UNSET
    resource_count: int | Unset = UNSET
    resources: list[ObjectRef] | Unset = UNSET
    roles_after: list[str] | Unset = UNSET
    roles_before: list[str] | Unset = UNSET
    via: str | Unset = UNSET
    via_hidden: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        effect: str | Unset = UNSET
        if not isinstance(self.effect, Unset):
            effect = self.effect.value

        member_count = self.member_count

        name = self.name

        other_resources = self.other_resources

        principal: dict[str, Any] | Unset = UNSET
        if not isinstance(self.principal, Unset):
            principal = self.principal.to_dict()

        refused = self.refused

        resource_count = self.resource_count

        resources: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.resources, Unset):
            resources = []
            for resources_item_data in self.resources:
                resources_item = resources_item_data.to_dict()
                resources.append(resources_item)

        roles_after: list[str] | Unset = UNSET
        if not isinstance(self.roles_after, Unset):
            roles_after = self.roles_after

        roles_before: list[str] | Unset = UNSET
        if not isinstance(self.roles_before, Unset):
            roles_before = self.roles_before

        via = self.via

        via_hidden = self.via_hidden

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if effect is not UNSET:
            field_dict["effect"] = effect
        if member_count is not UNSET:
            field_dict["member_count"] = member_count
        if name is not UNSET:
            field_dict["name"] = name
        if other_resources is not UNSET:
            field_dict["other_resources"] = other_resources
        if principal is not UNSET:
            field_dict["principal"] = principal
        if refused is not UNSET:
            field_dict["refused"] = refused
        if resource_count is not UNSET:
            field_dict["resource_count"] = resource_count
        if resources is not UNSET:
            field_dict["resources"] = resources
        if roles_after is not UNSET:
            field_dict["roles_after"] = roles_after
        if roles_before is not UNSET:
            field_dict["roles_before"] = roles_before
        if via is not UNSET:
            field_dict["via"] = via
        if via_hidden is not UNSET:
            field_dict["via_hidden"] = via_hidden

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.object_ref import ObjectRef
        from ..models.permission_principal import PermissionPrincipal

        d = dict(src_dict)
        _effect = d.pop("effect", UNSET)
        effect: AccessChangeEffect | Unset
        if isinstance(_effect, Unset):
            effect = UNSET
        else:
            effect = AccessChangeEffect(_effect)

        member_count = d.pop("member_count", UNSET)

        name = d.pop("name", UNSET)

        other_resources = d.pop("other_resources", UNSET)

        _principal = d.pop("principal", UNSET)
        principal: PermissionPrincipal | Unset
        if isinstance(_principal, Unset):
            principal = UNSET
        else:
            principal = PermissionPrincipal.from_dict(_principal)

        refused = d.pop("refused", UNSET)

        resource_count = d.pop("resource_count", UNSET)

        _resources = d.pop("resources", UNSET)
        resources: list[ObjectRef] | Unset = UNSET
        if _resources is not UNSET:
            resources = []
            for resources_item_data in _resources:
                resources_item = ObjectRef.from_dict(resources_item_data)

                resources.append(resources_item)

        roles_after = cast(list[str], d.pop("roles_after", UNSET))

        roles_before = cast(list[str], d.pop("roles_before", UNSET))

        via = d.pop("via", UNSET)

        via_hidden = d.pop("via_hidden", UNSET)

        access_change = cls(
            effect=effect,
            member_count=member_count,
            name=name,
            other_resources=other_resources,
            principal=principal,
            refused=refused,
            resource_count=resource_count,
            resources=resources,
            roles_after=roles_after,
            roles_before=roles_before,
            via=via,
            via_hidden=via_hidden,
        )

        access_change.additional_properties = d
        return access_change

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
