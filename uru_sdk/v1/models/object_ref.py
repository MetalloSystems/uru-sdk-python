from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.object_ref_kind import ObjectRefKind
from ..types import UNSET, Unset

T = TypeVar("T", bound="ObjectRef")


@_attrs_define
class ObjectRef:
    """The object whose permissions decide: the object itself, else the nearest object above it carrying any of the
    principal's permissions, else the fleet. Absent for fleet_admin and none.

        Attributes:
            id (str | Unset): The object's UUID. 00000000-0000-0000-0000-000000000000 is the fleet.
            kind (ObjectRefKind | Unset): Its kind.
            name (str | Unset): Its name, empty for the fleet.
    """

    id: str | Unset = UNSET
    kind: ObjectRefKind | Unset = UNSET
    name: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        kind: str | Unset = UNSET
        if not isinstance(self.kind, Unset):
            kind = self.kind.value

        name = self.name

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if id is not UNSET:
            field_dict["id"] = id
        if kind is not UNSET:
            field_dict["kind"] = kind
        if name is not UNSET:
            field_dict["name"] = name

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id", UNSET)

        _kind = d.pop("kind", UNSET)
        kind: ObjectRefKind | Unset
        if isinstance(_kind, Unset):
            kind = UNSET
        else:
            kind = ObjectRefKind(_kind)

        name = d.pop("name", UNSET)

        object_ref = cls(
            id=id,
            kind=kind,
            name=name,
        )

        object_ref.additional_properties = d
        return object_ref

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
