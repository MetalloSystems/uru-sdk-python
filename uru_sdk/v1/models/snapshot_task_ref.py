from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="SnapshotTaskRef")


@_attrs_define
class SnapshotTaskRef:
    """
    Attributes:
        snapshot_id (str | Unset): The UUID of the new snapshot, readable with GET /snapshots/{id} while it is taken.
        task_id (str | Unset): The UUID of the task. Poll it with GET /tasks/{id} until its status is done or failed.
        vm_id (str | Unset): The UUID of the VM the snapshot is of.
    """

    snapshot_id: str | Unset = UNSET
    task_id: str | Unset = UNSET
    vm_id: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        snapshot_id = self.snapshot_id

        task_id = self.task_id

        vm_id = self.vm_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if snapshot_id is not UNSET:
            field_dict["snapshot_id"] = snapshot_id
        if task_id is not UNSET:
            field_dict["task_id"] = task_id
        if vm_id is not UNSET:
            field_dict["vm_id"] = vm_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        snapshot_id = d.pop("snapshot_id", UNSET)

        task_id = d.pop("task_id", UNSET)

        vm_id = d.pop("vm_id", UNSET)

        snapshot_task_ref = cls(
            snapshot_id=snapshot_id,
            task_id=task_id,
            vm_id=vm_id,
        )

        snapshot_task_ref.additional_properties = d
        return snapshot_task_ref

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
