from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.folder_info_access import FolderInfoAccess
from ..models.folder_info_resource_type import FolderInfoResourceType
from ..types import UNSET, Unset

T = TypeVar("T", bound="FolderInfo")


@_attrs_define
class FolderInfo:
    """
    Attributes:
        access (FolderInfoAccess | Unset): path for a folder the caller does not read but sees because something it
            reads is inside: only its id, name, resource type and parent are given. Absent otherwise.
        created_at (str | Unset): When the folder was created.
        id (str | Unset): The folder's UUID.
        name (str | Unset): The folder's name, unique among the folders with the same parent and resource type.
        parent_id (str | Unset): The UUID of the folder this one is inside. Null for a root-level folder.
        resource_type (FolderInfoResourceType | Unset): What the folder holds: vm, datastore, network (a Network folder
            holds networks, routers and security groups) or image. A folder only holds its own type, and so does everything
            nested in it.
        updated_at (str | Unset): When the folder was last renamed or moved.
    """

    access: FolderInfoAccess | Unset = UNSET
    created_at: str | Unset = UNSET
    id: str | Unset = UNSET
    name: str | Unset = UNSET
    parent_id: str | Unset = UNSET
    resource_type: FolderInfoResourceType | Unset = UNSET
    updated_at: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        access: str | Unset = UNSET
        if not isinstance(self.access, Unset):
            access = self.access.value

        created_at = self.created_at

        id = self.id

        name = self.name

        parent_id = self.parent_id

        resource_type: str | Unset = UNSET
        if not isinstance(self.resource_type, Unset):
            resource_type = self.resource_type.value

        updated_at = self.updated_at

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if access is not UNSET:
            field_dict["access"] = access
        if created_at is not UNSET:
            field_dict["created_at"] = created_at
        if id is not UNSET:
            field_dict["id"] = id
        if name is not UNSET:
            field_dict["name"] = name
        if parent_id is not UNSET:
            field_dict["parent_id"] = parent_id
        if resource_type is not UNSET:
            field_dict["resource_type"] = resource_type
        if updated_at is not UNSET:
            field_dict["updated_at"] = updated_at

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _access = d.pop("access", UNSET)
        access: FolderInfoAccess | Unset
        if isinstance(_access, Unset):
            access = UNSET
        else:
            access = FolderInfoAccess(_access)

        created_at = d.pop("created_at", UNSET)

        id = d.pop("id", UNSET)

        name = d.pop("name", UNSET)

        parent_id = d.pop("parent_id", UNSET)

        _resource_type = d.pop("resource_type", UNSET)
        resource_type: FolderInfoResourceType | Unset
        if isinstance(_resource_type, Unset):
            resource_type = UNSET
        else:
            resource_type = FolderInfoResourceType(_resource_type)

        updated_at = d.pop("updated_at", UNSET)

        folder_info = cls(
            access=access,
            created_at=created_at,
            id=id,
            name=name,
            parent_id=parent_id,
            resource_type=resource_type,
            updated_at=updated_at,
        )

        folder_info.additional_properties = d
        return folder_info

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
