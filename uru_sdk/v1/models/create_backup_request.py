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
        datastore_id (str): The UUID of the datastore the backup is stored in.
        name (str): The backup's display name.
        description (str | Unset): Free text about the backup. Optional.
        mode (CreateBackupRequestMode | Unset): How the backup is built. auto (the default when empty) is incremental
            when a usable chain exists, else full. full reads the whole disk again and ends the existing chain.
            synthetic_full merges the existing chain without reading the guest. A VM with a disk on an lvmthin datastore
            only backs up in full, so auto becomes full and synthetic_full is refused.
    """

    datastore_id: str
    name: str
    description: str | Unset = UNSET
    mode: CreateBackupRequestMode | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        datastore_id = self.datastore_id

        name = self.name

        description = self.description

        mode: str | Unset = UNSET
        if not isinstance(self.mode, Unset):
            mode = self.mode.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "datastore_id": datastore_id,
                "name": name,
            }
        )
        if description is not UNSET:
            field_dict["description"] = description
        if mode is not UNSET:
            field_dict["mode"] = mode

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        datastore_id = d.pop("datastore_id")

        name = d.pop("name")

        description = d.pop("description", UNSET)

        _mode = d.pop("mode", UNSET)
        mode: CreateBackupRequestMode | Unset
        if isinstance(_mode, Unset):
            mode = UNSET
        else:
            mode = CreateBackupRequestMode(_mode)

        create_backup_request = cls(
            datastore_id=datastore_id,
            name=name,
            description=description,
            mode=mode,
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
