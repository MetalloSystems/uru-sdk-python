from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.privilege_check_kind import PrivilegeCheckKind
from ..types import UNSET, Unset

T = TypeVar("T", bound="PrivilegeCheck")


@_attrs_define
class PrivilegeCheck:
    """
    Attributes:
        privilege (str): The privilege, as GET /privileges lists it.
        kind (PrivilegeCheckKind | Unset): Asks about an object not made yet instead, as a create or a move into a
            folder is checked: the kind it would be, with org_parent_id and place_parent_id where it would sit. Not with
            object_id.
        object_id (str | Unset): The object's UUID, 00000000-0000-0000-0000-000000000000 for the fleet itself. Omitted,
            with no kind either, asks whether any role the caller holds, anywhere, gives the privilege.
        org_parent_id (str | Unset): With kind, the folder it would be filed in (a backup's VM). Omitted is none.
        place_parent_id (str | Unset): With kind, the cluster or node it would be placed in. Omitted is none.
    """

    privilege: str
    kind: PrivilegeCheckKind | Unset = UNSET
    object_id: str | Unset = UNSET
    org_parent_id: str | Unset = UNSET
    place_parent_id: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        privilege = self.privilege

        kind: str | Unset = UNSET
        if not isinstance(self.kind, Unset):
            kind = self.kind.value

        object_id = self.object_id

        org_parent_id = self.org_parent_id

        place_parent_id = self.place_parent_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "privilege": privilege,
            }
        )
        if kind is not UNSET:
            field_dict["kind"] = kind
        if object_id is not UNSET:
            field_dict["object_id"] = object_id
        if org_parent_id is not UNSET:
            field_dict["org_parent_id"] = org_parent_id
        if place_parent_id is not UNSET:
            field_dict["place_parent_id"] = place_parent_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        privilege = d.pop("privilege")

        _kind = d.pop("kind", UNSET)
        kind: PrivilegeCheckKind | Unset
        if isinstance(_kind, Unset):
            kind = UNSET
        else:
            kind = PrivilegeCheckKind(_kind)

        object_id = d.pop("object_id", UNSET)

        org_parent_id = d.pop("org_parent_id", UNSET)

        place_parent_id = d.pop("place_parent_id", UNSET)

        privilege_check = cls(
            privilege=privilege,
            kind=kind,
            object_id=object_id,
            org_parent_id=org_parent_id,
            place_parent_id=place_parent_id,
        )

        privilege_check.additional_properties = d
        return privilege_check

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
