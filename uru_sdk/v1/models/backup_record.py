from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.backup_record_status import BackupRecordStatus
from ..types import UNSET, Unset

T = TypeVar("T", bound="BackupRecord")


@_attrs_define
class BackupRecord:
    """
    Attributes:
        created_at (str | Unset): When the backup was requested.
        datastore_id (str | Unset): The UUID of the datastore that holds the backup's data. Absent for a backup on a
            storage endpoint.
        description (str | Unset): Free text about the backup. Absent when empty.
        error (str | Unset): Why the backup failed. Absent unless Status is error.
        id (str | Unset): The backup's UUID.
        name (str | Unset): The backup's name.
        prefix (str | Unset): The key prefix the backup's objects are under in the endpoint's bucket. Absent when empty.
        quiesced (bool | Unset): Means the guest's file systems were frozen as the backup's point in time was fixed. A
            backup of a stopped VM is never frozen.
        status (BackupRecordStatus | Unset): Where the backup stands: creating while it is taken, ready when it can be
            restored, deleting while it is removed, error when taking it failed.
        storage_endpoint_id (str | Unset): The UUID of the storage endpoint whose bucket holds the backup's data. Absent
            for a backup on a datastore.
        vm_id (str | Unset): The UUID of the VM the backup was taken from. Absent once that VM is deleted, because a
            backup outlives its VM.
        vm_name (str | Unset): The VM's name when the backup was taken.
    """

    created_at: str | Unset = UNSET
    datastore_id: str | Unset = UNSET
    description: str | Unset = UNSET
    error: str | Unset = UNSET
    id: str | Unset = UNSET
    name: str | Unset = UNSET
    prefix: str | Unset = UNSET
    quiesced: bool | Unset = UNSET
    status: BackupRecordStatus | Unset = UNSET
    storage_endpoint_id: str | Unset = UNSET
    vm_id: str | Unset = UNSET
    vm_name: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        created_at = self.created_at

        datastore_id = self.datastore_id

        description = self.description

        error = self.error

        id = self.id

        name = self.name

        prefix = self.prefix

        quiesced = self.quiesced

        status: str | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status.value

        storage_endpoint_id = self.storage_endpoint_id

        vm_id = self.vm_id

        vm_name = self.vm_name

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if created_at is not UNSET:
            field_dict["created_at"] = created_at
        if datastore_id is not UNSET:
            field_dict["datastore_id"] = datastore_id
        if description is not UNSET:
            field_dict["description"] = description
        if error is not UNSET:
            field_dict["error"] = error
        if id is not UNSET:
            field_dict["id"] = id
        if name is not UNSET:
            field_dict["name"] = name
        if prefix is not UNSET:
            field_dict["prefix"] = prefix
        if quiesced is not UNSET:
            field_dict["quiesced"] = quiesced
        if status is not UNSET:
            field_dict["status"] = status
        if storage_endpoint_id is not UNSET:
            field_dict["storage_endpoint_id"] = storage_endpoint_id
        if vm_id is not UNSET:
            field_dict["vm_id"] = vm_id
        if vm_name is not UNSET:
            field_dict["vm_name"] = vm_name

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        created_at = d.pop("created_at", UNSET)

        datastore_id = d.pop("datastore_id", UNSET)

        description = d.pop("description", UNSET)

        error = d.pop("error", UNSET)

        id = d.pop("id", UNSET)

        name = d.pop("name", UNSET)

        prefix = d.pop("prefix", UNSET)

        quiesced = d.pop("quiesced", UNSET)

        _status = d.pop("status", UNSET)
        status: BackupRecordStatus | Unset
        if isinstance(_status, Unset):
            status = UNSET
        else:
            status = BackupRecordStatus(_status)

        storage_endpoint_id = d.pop("storage_endpoint_id", UNSET)

        vm_id = d.pop("vm_id", UNSET)

        vm_name = d.pop("vm_name", UNSET)

        backup_record = cls(
            created_at=created_at,
            datastore_id=datastore_id,
            description=description,
            error=error,
            id=id,
            name=name,
            prefix=prefix,
            quiesced=quiesced,
            status=status,
            storage_endpoint_id=storage_endpoint_id,
            vm_id=vm_id,
            vm_name=vm_name,
        )

        backup_record.additional_properties = d
        return backup_record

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
