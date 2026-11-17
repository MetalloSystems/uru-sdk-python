from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.permission_principal import PermissionPrincipal


T = TypeVar("T", bound="PermissionRequest")


@_attrs_define
class PermissionRequest:
    """
    Attributes:
        object_id (str): The UUID of the object, 00000000-0000-0000-0000-000000000000 for the whole fleet.
        principal (PermissionPrincipal): Who to give it to.
        role_id (str): The UUID of the role to give.
        propagate (bool | Unset): True for the role to apply to everything below the object too. A built-in role always
            propagates.
    """

    object_id: str
    principal: PermissionPrincipal
    role_id: str
    propagate: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        object_id = self.object_id

        principal = self.principal.to_dict()

        role_id = self.role_id

        propagate = self.propagate

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "object_id": object_id,
                "principal": principal,
                "role_id": role_id,
            }
        )
        if propagate is not UNSET:
            field_dict["propagate"] = propagate

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.permission_principal import PermissionPrincipal

        d = dict(src_dict)
        object_id = d.pop("object_id")

        principal = PermissionPrincipal.from_dict(d.pop("principal"))

        role_id = d.pop("role_id")

        propagate = d.pop("propagate", UNSET)

        permission_request = cls(
            object_id=object_id,
            principal=principal,
            role_id=role_id,
            propagate=propagate,
        )

        permission_request.additional_properties = d
        return permission_request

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
