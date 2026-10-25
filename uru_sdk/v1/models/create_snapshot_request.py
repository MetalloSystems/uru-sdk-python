from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="CreateSnapshotRequest")


@_attrs_define
class CreateSnapshotRequest:
    """
    Attributes:
        name (str): The snapshot's name, 1 to 64 characters from A-Z, a-z, 0-9, dot, underscore and hyphen.
        description (str | Unset): Free text about the snapshot. Optional.
        include_memory (bool | Unset): Also saves the VM's memory, so a revert resumes the running state. It is refused
            (409) when the VM cannot capture memory. Off by default.
    """

    name: str
    description: str | Unset = UNSET
    include_memory: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        description = self.description

        include_memory = self.include_memory

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "name": name,
            }
        )
        if description is not UNSET:
            field_dict["description"] = description
        if include_memory is not UNSET:
            field_dict["include_memory"] = include_memory

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        name = d.pop("name")

        description = d.pop("description", UNSET)

        include_memory = d.pop("include_memory", UNSET)

        create_snapshot_request = cls(
            name=name,
            description=description,
            include_memory=include_memory,
        )

        create_snapshot_request.additional_properties = d
        return create_snapshot_request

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
