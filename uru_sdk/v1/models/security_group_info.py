from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="SecurityGroupInfo")


@_attrs_define
class SecurityGroupInfo:
    """
    Attributes:
        description (str | Unset): Free text about the group. Empty when none was set.
        folder_id (str | Unset): The Network folder the group is filed in; omitted when it is in none.
        name (str | Unset): The group's name. It must be unique.
        uuid (str | Unset): The security group's ID.
    """

    description: str | Unset = UNSET
    folder_id: str | Unset = UNSET
    name: str | Unset = UNSET
    uuid: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        description = self.description

        folder_id = self.folder_id

        name = self.name

        uuid = self.uuid

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if description is not UNSET:
            field_dict["description"] = description
        if folder_id is not UNSET:
            field_dict["folder_id"] = folder_id
        if name is not UNSET:
            field_dict["name"] = name
        if uuid is not UNSET:
            field_dict["uuid"] = uuid

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        description = d.pop("description", UNSET)

        folder_id = d.pop("folder_id", UNSET)

        name = d.pop("name", UNSET)

        uuid = d.pop("uuid", UNSET)

        security_group_info = cls(
            description=description,
            folder_id=folder_id,
            name=name,
            uuid=uuid,
        )

        security_group_info.additional_properties = d
        return security_group_info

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
