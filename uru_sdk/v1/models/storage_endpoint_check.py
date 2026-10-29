from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.storage_endpoint_check_name import StorageEndpointCheckName
from ..models.storage_endpoint_check_status import StorageEndpointCheckStatus
from ..types import UNSET, Unset

T = TypeVar("T", bound="StorageEndpointCheck")


@_attrs_define
class StorageEndpointCheck:
    """
    Attributes:
        message (str | Unset): What the check found, and on a failure what to check.
        name (StorageEndpointCheckName | Unset): credentials, bucket, write, read or delete.
        status (StorageEndpointCheckStatus | Unset): How the check ended. skipped is a check that did not run: the
            credentials of a static key, or any check after a failed one.
    """

    message: str | Unset = UNSET
    name: StorageEndpointCheckName | Unset = UNSET
    status: StorageEndpointCheckStatus | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        message = self.message

        name: str | Unset = UNSET
        if not isinstance(self.name, Unset):
            name = self.name.value

        status: str | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if message is not UNSET:
            field_dict["message"] = message
        if name is not UNSET:
            field_dict["name"] = name
        if status is not UNSET:
            field_dict["status"] = status

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        message = d.pop("message", UNSET)

        _name = d.pop("name", UNSET)
        name: StorageEndpointCheckName | Unset
        if isinstance(_name, Unset):
            name = UNSET
        else:
            name = StorageEndpointCheckName(_name)

        _status = d.pop("status", UNSET)
        status: StorageEndpointCheckStatus | Unset
        if isinstance(_status, Unset):
            status = UNSET
        else:
            status = StorageEndpointCheckStatus(_status)

        storage_endpoint_check = cls(
            message=message,
            name=name,
            status=status,
        )

        storage_endpoint_check.additional_properties = d
        return storage_endpoint_check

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
