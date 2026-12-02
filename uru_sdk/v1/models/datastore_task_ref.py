from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="DatastoreTaskRef")


@_attrs_define
class DatastoreTaskRef:
    """
    Attributes:
        datastore_id (str | Unset): The UUID of the datastore the work is on.
        disk_id (str | Unset): The UUID of the disk the work makes, for a disk made before any VM (POST
            /datastores/{id}/volumes). Omitted for any other work.
        task_id (str | Unset): The UUID of the task to follow with GET /tasks/{id}.
    """

    datastore_id: str | Unset = UNSET
    disk_id: str | Unset = UNSET
    task_id: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        datastore_id = self.datastore_id

        disk_id = self.disk_id

        task_id = self.task_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if datastore_id is not UNSET:
            field_dict["datastore_id"] = datastore_id
        if disk_id is not UNSET:
            field_dict["disk_id"] = disk_id
        if task_id is not UNSET:
            field_dict["task_id"] = task_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        datastore_id = d.pop("datastore_id", UNSET)

        disk_id = d.pop("disk_id", UNSET)

        task_id = d.pop("task_id", UNSET)

        datastore_task_ref = cls(
            datastore_id=datastore_id,
            disk_id=disk_id,
            task_id=task_id,
        )

        datastore_task_ref.additional_properties = d
        return datastore_task_ref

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
