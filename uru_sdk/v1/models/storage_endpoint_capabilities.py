from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.storage_endpoint_capabilities_object_lock import StorageEndpointCapabilitiesObjectLock
from ..models.storage_endpoint_capabilities_versioning import StorageEndpointCapabilitiesVersioning
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.storage_endpoint_lock_default import StorageEndpointLockDefault


T = TypeVar("T", bound="StorageEndpointCapabilities")


@_attrs_define
class StorageEndpointCapabilities:
    """What the bucket offers, once the bucket check passed.

    Attributes:
        object_lock (StorageEndpointCapabilitiesObjectLock | Unset): The bucket's Object Lock. unknown when the store
            refuses to say or does not implement it.
        object_lock_default (StorageEndpointLockDefault | Unset): The retention every new object gets, when Object Lock
            sets a default.
        versioning (StorageEndpointCapabilitiesVersioning | Unset): The bucket's versioning. unknown when the store
            refuses to say or does not implement it.
    """

    object_lock: StorageEndpointCapabilitiesObjectLock | Unset = UNSET
    object_lock_default: StorageEndpointLockDefault | Unset = UNSET
    versioning: StorageEndpointCapabilitiesVersioning | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        object_lock: str | Unset = UNSET
        if not isinstance(self.object_lock, Unset):
            object_lock = self.object_lock.value

        object_lock_default: dict[str, Any] | Unset = UNSET
        if not isinstance(self.object_lock_default, Unset):
            object_lock_default = self.object_lock_default.to_dict()

        versioning: str | Unset = UNSET
        if not isinstance(self.versioning, Unset):
            versioning = self.versioning.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if object_lock is not UNSET:
            field_dict["object_lock"] = object_lock
        if object_lock_default is not UNSET:
            field_dict["object_lock_default"] = object_lock_default
        if versioning is not UNSET:
            field_dict["versioning"] = versioning

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.storage_endpoint_lock_default import StorageEndpointLockDefault

        d = dict(src_dict)
        _object_lock = d.pop("object_lock", UNSET)
        object_lock: StorageEndpointCapabilitiesObjectLock | Unset
        if isinstance(_object_lock, Unset):
            object_lock = UNSET
        else:
            object_lock = StorageEndpointCapabilitiesObjectLock(_object_lock)

        _object_lock_default = d.pop("object_lock_default", UNSET)
        object_lock_default: StorageEndpointLockDefault | Unset
        if isinstance(_object_lock_default, Unset):
            object_lock_default = UNSET
        else:
            object_lock_default = StorageEndpointLockDefault.from_dict(_object_lock_default)

        _versioning = d.pop("versioning", UNSET)
        versioning: StorageEndpointCapabilitiesVersioning | Unset
        if isinstance(_versioning, Unset):
            versioning = UNSET
        else:
            versioning = StorageEndpointCapabilitiesVersioning(_versioning)

        storage_endpoint_capabilities = cls(
            object_lock=object_lock,
            object_lock_default=object_lock_default,
            versioning=versioning,
        )

        storage_endpoint_capabilities.additional_properties = d
        return storage_endpoint_capabilities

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
