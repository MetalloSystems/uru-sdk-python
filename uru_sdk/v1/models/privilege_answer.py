from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.privilege_answer_kind import PrivilegeAnswerKind
from ..types import UNSET, Unset

T = TypeVar("T", bound="PrivilegeAnswer")


@_attrs_define
class PrivilegeAnswer:
    """
    Attributes:
        allowed (bool | Unset): Whether the caller holds it there. An object that does not exist is answered as one
            directly under the fleet would be.
        kind (PrivilegeAnswerKind | Unset): The kind asked about, for an object not made yet.
        object_id (str | Unset): The object asked about, absent for a question about anywhere or about an object not
            made yet.
        org_parent_id (str | Unset): The folder asked about, for an object not made yet.
        place_parent_id (str | Unset): The cluster or node asked about, for an object not made yet.
        privilege (str | Unset): The privilege asked about.
    """

    allowed: bool | Unset = UNSET
    kind: PrivilegeAnswerKind | Unset = UNSET
    object_id: str | Unset = UNSET
    org_parent_id: str | Unset = UNSET
    place_parent_id: str | Unset = UNSET
    privilege: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        allowed = self.allowed

        kind: str | Unset = UNSET
        if not isinstance(self.kind, Unset):
            kind = self.kind.value

        object_id = self.object_id

        org_parent_id = self.org_parent_id

        place_parent_id = self.place_parent_id

        privilege = self.privilege

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if allowed is not UNSET:
            field_dict["allowed"] = allowed
        if kind is not UNSET:
            field_dict["kind"] = kind
        if object_id is not UNSET:
            field_dict["object_id"] = object_id
        if org_parent_id is not UNSET:
            field_dict["org_parent_id"] = org_parent_id
        if place_parent_id is not UNSET:
            field_dict["place_parent_id"] = place_parent_id
        if privilege is not UNSET:
            field_dict["privilege"] = privilege

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        allowed = d.pop("allowed", UNSET)

        _kind = d.pop("kind", UNSET)
        kind: PrivilegeAnswerKind | Unset
        if isinstance(_kind, Unset):
            kind = UNSET
        else:
            kind = PrivilegeAnswerKind(_kind)

        object_id = d.pop("object_id", UNSET)

        org_parent_id = d.pop("org_parent_id", UNSET)

        place_parent_id = d.pop("place_parent_id", UNSET)

        privilege = d.pop("privilege", UNSET)

        privilege_answer = cls(
            allowed=allowed,
            kind=kind,
            object_id=object_id,
            org_parent_id=org_parent_id,
            place_parent_id=place_parent_id,
            privilege=privilege,
        )

        privilege_answer.additional_properties = d
        return privilege_answer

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
