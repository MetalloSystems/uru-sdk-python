from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="Privilege")


@_attrs_define
class Privilege:
    """
    Attributes:
        category (str | Unset): The group it is listed under: vm, folder, cluster, node, datastore, network, common or
            fleet.
        description (str | Unset): What it lets its holder do.
        kinds (list[str] | Unset): The kinds of object it applies to. fleet is the whole fleet only, anywhere is held
            when any role the principal holds gives it.
        name (str | Unset): The privilege's name, such as vm.power.
        read (bool | Unset): True for a read privilege, which Fleet Read Only holds.
        requires (list[str] | Unset): The privileges a role holding this one must also hold.
    """

    category: str | Unset = UNSET
    description: str | Unset = UNSET
    kinds: list[str] | Unset = UNSET
    name: str | Unset = UNSET
    read: bool | Unset = UNSET
    requires: list[str] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        category = self.category

        description = self.description

        kinds: list[str] | Unset = UNSET
        if not isinstance(self.kinds, Unset):
            kinds = self.kinds

        name = self.name

        read = self.read

        requires: list[str] | Unset = UNSET
        if not isinstance(self.requires, Unset):
            requires = self.requires

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if category is not UNSET:
            field_dict["category"] = category
        if description is not UNSET:
            field_dict["description"] = description
        if kinds is not UNSET:
            field_dict["kinds"] = kinds
        if name is not UNSET:
            field_dict["name"] = name
        if read is not UNSET:
            field_dict["read"] = read
        if requires is not UNSET:
            field_dict["requires"] = requires

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        category = d.pop("category", UNSET)

        description = d.pop("description", UNSET)

        kinds = cast(list[str], d.pop("kinds", UNSET))

        name = d.pop("name", UNSET)

        read = d.pop("read", UNSET)

        requires = cast(list[str], d.pop("requires", UNSET))

        privilege = cls(
            category=category,
            description=description,
            kinds=kinds,
            name=name,
            read=read,
            requires=requires,
        )

        privilege.additional_properties = d
        return privilege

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
