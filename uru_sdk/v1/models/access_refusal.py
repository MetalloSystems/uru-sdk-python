from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.access_refusal_effect import AccessRefusalEffect
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.object_ref import ObjectRef


T = TypeVar("T", bound="AccessRefusal")


@_attrs_define
class AccessRefusal:
    """Set when the move would be refused: the first access it moves beyond what the caller holds.

    Attributes:
        effect (AccessRefusalEffect | Unset): How it would change, as AccessChange's effect.
        missing (list[str] | Unset): The privileges that access gives or gave there which the caller does not hold.
        name (str | Unset): Whose access, empty when details are hidden.
        resource (ObjectRef | Unset): The resource, empty when details are hidden and when the caller may not read it.
        roles_after (list[str] | Unset): The roles that would decide after, empty when details are hidden.
        roles_before (list[str] | Unset): The roles that decided before, empty when details are hidden.
    """

    effect: AccessRefusalEffect | Unset = UNSET
    missing: list[str] | Unset = UNSET
    name: str | Unset = UNSET
    resource: ObjectRef | Unset = UNSET
    roles_after: list[str] | Unset = UNSET
    roles_before: list[str] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        effect: str | Unset = UNSET
        if not isinstance(self.effect, Unset):
            effect = self.effect.value

        missing: list[str] | Unset = UNSET
        if not isinstance(self.missing, Unset):
            missing = self.missing

        name = self.name

        resource: dict[str, Any] | Unset = UNSET
        if not isinstance(self.resource, Unset):
            resource = self.resource.to_dict()

        roles_after: list[str] | Unset = UNSET
        if not isinstance(self.roles_after, Unset):
            roles_after = self.roles_after

        roles_before: list[str] | Unset = UNSET
        if not isinstance(self.roles_before, Unset):
            roles_before = self.roles_before

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if effect is not UNSET:
            field_dict["effect"] = effect
        if missing is not UNSET:
            field_dict["missing"] = missing
        if name is not UNSET:
            field_dict["name"] = name
        if resource is not UNSET:
            field_dict["resource"] = resource
        if roles_after is not UNSET:
            field_dict["roles_after"] = roles_after
        if roles_before is not UNSET:
            field_dict["roles_before"] = roles_before

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.object_ref import ObjectRef

        d = dict(src_dict)
        _effect = d.pop("effect", UNSET)
        effect: AccessRefusalEffect | Unset
        if isinstance(_effect, Unset):
            effect = UNSET
        else:
            effect = AccessRefusalEffect(_effect)

        missing = cast(list[str], d.pop("missing", UNSET))

        name = d.pop("name", UNSET)

        _resource = d.pop("resource", UNSET)
        resource: ObjectRef | Unset
        if isinstance(_resource, Unset):
            resource = UNSET
        else:
            resource = ObjectRef.from_dict(_resource)

        roles_after = cast(list[str], d.pop("roles_after", UNSET))

        roles_before = cast(list[str], d.pop("roles_before", UNSET))

        access_refusal = cls(
            effect=effect,
            missing=missing,
            name=name,
            resource=resource,
            roles_after=roles_after,
            roles_before=roles_before,
        )

        access_refusal.additional_properties = d
        return access_refusal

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
