from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.object_ref import ObjectRef
    from ..models.permission_principal import PermissionPrincipal


T = TypeVar("T", bound="AccessKept")


@_attrs_define
class AccessKept:
    """
    Attributes:
        name (str | Unset): The principal's name.
        on (ObjectRef | Unset): The resource, empty when details are hidden and when the caller may not read it.
        principal (PermissionPrincipal | Unset): Who holds it.
    """

    name: str | Unset = UNSET
    on: ObjectRef | Unset = UNSET
    principal: PermissionPrincipal | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        on: dict[str, Any] | Unset = UNSET
        if not isinstance(self.on, Unset):
            on = self.on.to_dict()

        principal: dict[str, Any] | Unset = UNSET
        if not isinstance(self.principal, Unset):
            principal = self.principal.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if name is not UNSET:
            field_dict["name"] = name
        if on is not UNSET:
            field_dict["on"] = on
        if principal is not UNSET:
            field_dict["principal"] = principal

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.object_ref import ObjectRef
        from ..models.permission_principal import PermissionPrincipal

        d = dict(src_dict)
        name = d.pop("name", UNSET)

        _on = d.pop("on", UNSET)
        on: ObjectRef | Unset
        if isinstance(_on, Unset):
            on = UNSET
        else:
            on = ObjectRef.from_dict(_on)

        _principal = d.pop("principal", UNSET)
        principal: PermissionPrincipal | Unset
        if isinstance(_principal, Unset):
            principal = UNSET
        else:
            principal = PermissionPrincipal.from_dict(_principal)

        access_kept = cls(
            name=name,
            on=on,
            principal=principal,
        )

        access_kept.additional_properties = d
        return access_kept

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
