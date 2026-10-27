from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="UpdateClusterBody")


@_attrs_define
class UpdateClusterBody:
    """
    Attributes:
        color (str | Unset): A palette name such as red or teal-soft. An empty string clears it. Omitted leaves it as it
            is.
        description (str | Unset): Free text about the cluster. An empty string clears it. Omitted leaves it as it is.
        name (str | Unset): The cluster's new display name, 1 to 64 characters and unique. Omitted leaves it as it is.
    """

    color: str | Unset = UNSET
    description: str | Unset = UNSET
    name: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        color = self.color

        description = self.description

        name = self.name

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if color is not UNSET:
            field_dict["color"] = color
        if description is not UNSET:
            field_dict["description"] = description
        if name is not UNSET:
            field_dict["name"] = name

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        color = d.pop("color", UNSET)

        description = d.pop("description", UNSET)

        name = d.pop("name", UNSET)

        update_cluster_body = cls(
            color=color,
            description=description,
            name=name,
        )

        update_cluster_body.additional_properties = d
        return update_cluster_body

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
