from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.datastore_task_type import DatastoreTaskType
from ..types import UNSET, Unset

T = TypeVar("T", bound="DatastoreTask")


@_attrs_define
class DatastoreTask:
    """The work running on the datastore (building, growing, rebuilding or removing it), as far as it got. Omitted when
    none runs. Only a list or a get of datastores carries it.

        Attributes:
            id (str | Unset): The UUID of the task (GET /tasks/{id}).
            progress (int | Unset): How far it got (0 to 100), omitted while its node has reported none.
            progress_message (str | Unset): The step the task is on, in words. It may be set while Progress is not.
            type_ (DatastoreTaskType | Unset): What the task does: datastore.create, datastore.delete, datastore.disks.add,
                datastore.disk.replace, datastore.grow, datastore.leftover.wipe, datastore.import, datastore.volume.create,
                datastore.volume.fill, datastore.volume.delete or datastore.volume.flatten.
    """

    id: str | Unset = UNSET
    progress: int | Unset = UNSET
    progress_message: str | Unset = UNSET
    type_: DatastoreTaskType | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        progress = self.progress

        progress_message = self.progress_message

        type_: str | Unset = UNSET
        if not isinstance(self.type_, Unset):
            type_ = self.type_.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if id is not UNSET:
            field_dict["id"] = id
        if progress is not UNSET:
            field_dict["progress"] = progress
        if progress_message is not UNSET:
            field_dict["progress_message"] = progress_message
        if type_ is not UNSET:
            field_dict["type"] = type_

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id", UNSET)

        progress = d.pop("progress", UNSET)

        progress_message = d.pop("progress_message", UNSET)

        _type_ = d.pop("type", UNSET)
        type_: DatastoreTaskType | Unset
        if isinstance(_type_, Unset):
            type_ = UNSET
        else:
            type_ = DatastoreTaskType(_type_)

        datastore_task = cls(
            id=id,
            progress=progress,
            progress_message=progress_message,
            type_=type_,
        )

        datastore_task.additional_properties = d
        return datastore_task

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
