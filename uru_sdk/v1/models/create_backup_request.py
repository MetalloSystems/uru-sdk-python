from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.create_backup_request_mode import CreateBackupRequestMode
from ..types import UNSET, Unset

T = TypeVar("T", bound="CreateBackupRequest")


@_attrs_define
class CreateBackupRequest:
    """
    Attributes:
        name (str): The backup's display name.
        datastore_id (str | Unset): The UUID of the datastore the backup is stored in. Exactly one of datastore_id and
            storage_endpoint_id is required.
        description (str | Unset): Free text about the backup. Optional.
        mode (CreateBackupRequestMode | Unset): How the backup is built. auto (the default when empty) is incremental
            when a usable chain exists, else full. full reads the whole disk again and ends the existing chain.
            synthetic_full merges the existing chain without reading the guest. A VM with a disk on an lvmthin datastore,
            and a backup to a storage endpoint, are only taken in full, so auto becomes full and synthetic_full is refused.
        prefix (str | Unset): The key prefix the backup's objects go under in the endpoint's bucket, as <prefix>/<backup
            id>/. Only with storage_endpoint_id. At most 512 bytes of printable ASCII, no leading slash, and no empty, "."
            or ".." segment. A trailing slash is dropped.
        storage_endpoint_id (str | Unset): The UUID of the storage endpoint whose bucket the backup is stored in. Needs
            the fleet privilege storage_endpoint.use on top of backup.manage on the VM.
    """

    name: str
    datastore_id: str | Unset = UNSET
    description: str | Unset = UNSET
    mode: CreateBackupRequestMode | Unset = UNSET
    prefix: str | Unset = UNSET
    storage_endpoint_id: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        datastore_id = self.datastore_id

        description = self.description

        mode: str | Unset = UNSET
        if not isinstance(self.mode, Unset):
            mode = self.mode.value

        prefix = self.prefix

        storage_endpoint_id = self.storage_endpoint_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "name": name,
            }
        )
        if datastore_id is not UNSET:
            field_dict["datastore_id"] = datastore_id
        if description is not UNSET:
            field_dict["description"] = description
        if mode is not UNSET:
            field_dict["mode"] = mode
        if prefix is not UNSET:
            field_dict["prefix"] = prefix
        if storage_endpoint_id is not UNSET:
            field_dict["storage_endpoint_id"] = storage_endpoint_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        name = d.pop("name")

        datastore_id = d.pop("datastore_id", UNSET)

        description = d.pop("description", UNSET)

        _mode = d.pop("mode", UNSET)
        mode: CreateBackupRequestMode | Unset
        if isinstance(_mode, Unset):
            mode = UNSET
        else:
            mode = CreateBackupRequestMode(_mode)

        prefix = d.pop("prefix", UNSET)

        storage_endpoint_id = d.pop("storage_endpoint_id", UNSET)

        create_backup_request = cls(
            name=name,
            datastore_id=datastore_id,
            description=description,
            mode=mode,
            prefix=prefix,
            storage_endpoint_id=storage_endpoint_id,
        )

        create_backup_request.additional_properties = d
        return create_backup_request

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
