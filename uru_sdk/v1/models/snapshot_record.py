from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.snapshot_record_status import SnapshotRecordStatus
from ..types import UNSET, Unset

T = TypeVar("T", bound="SnapshotRecord")


@_attrs_define
class SnapshotRecord:
    """
    Attributes:
        created_at (str | Unset): When the snapshot was requested.
        description (str | Unset): Free text about the snapshot. Absent when empty.
        error (str | Unset): Why an operation on the snapshot failed. Absent unless Status is error.
        has_memory (bool | Unset): True when the snapshot also holds the VM's memory, so a revert resumes the running
            state.
        id (str | Unset): The snapshot's UUID.
        name (str | Unset): The snapshot's name, unique among the snapshots of one VM.
        quiesced (bool | Unset): Means the guest's file systems were frozen for the snapshot, so it holds what a clean
            flush would leave rather than what a power cut would. A memory snapshot is never frozen.
        status (SnapshotRecordStatus | Unset): Where the snapshot stands: creating while it is taken, ready when it can
            be used, reverting while the VM is rolled back to it, deleting while it is removed, error when an operation on
            it failed.
        vm_id (str | Unset): The UUID of the VM the snapshot belongs to.
    """

    created_at: str | Unset = UNSET
    description: str | Unset = UNSET
    error: str | Unset = UNSET
    has_memory: bool | Unset = UNSET
    id: str | Unset = UNSET
    name: str | Unset = UNSET
    quiesced: bool | Unset = UNSET
    status: SnapshotRecordStatus | Unset = UNSET
    vm_id: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        created_at = self.created_at

        description = self.description

        error = self.error

        has_memory = self.has_memory

        id = self.id

        name = self.name

        quiesced = self.quiesced

        status: str | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status.value

        vm_id = self.vm_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if created_at is not UNSET:
            field_dict["created_at"] = created_at
        if description is not UNSET:
            field_dict["description"] = description
        if error is not UNSET:
            field_dict["error"] = error
        if has_memory is not UNSET:
            field_dict["has_memory"] = has_memory
        if id is not UNSET:
            field_dict["id"] = id
        if name is not UNSET:
            field_dict["name"] = name
        if quiesced is not UNSET:
            field_dict["quiesced"] = quiesced
        if status is not UNSET:
            field_dict["status"] = status
        if vm_id is not UNSET:
            field_dict["vm_id"] = vm_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        created_at = d.pop("created_at", UNSET)

        description = d.pop("description", UNSET)

        error = d.pop("error", UNSET)

        has_memory = d.pop("has_memory", UNSET)

        id = d.pop("id", UNSET)

        name = d.pop("name", UNSET)

        quiesced = d.pop("quiesced", UNSET)

        _status = d.pop("status", UNSET)
        status: SnapshotRecordStatus | Unset
        if isinstance(_status, Unset):
            status = UNSET
        else:
            status = SnapshotRecordStatus(_status)

        vm_id = d.pop("vm_id", UNSET)

        snapshot_record = cls(
            created_at=created_at,
            description=description,
            error=error,
            has_memory=has_memory,
            id=id,
            name=name,
            quiesced=quiesced,
            status=status,
            vm_id=vm_id,
        )

        snapshot_record.additional_properties = d
        return snapshot_record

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
