from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.folder_node_resource_type import FolderNodeResourceType
from ..types import UNSET, Unset

T = TypeVar("T", bound="FolderNode")


@_attrs_define
class FolderNode:
    """
    Attributes:
        children (list[FolderNode] | Unset): The folders directly inside this one, each with its own subtree. Empty for
            a folder with no sub-folders.
        cluster_id (str | Unset): The cluster this folder is attached to, not part of its identity.
        created_at (str | Unset): When the folder was created.
        id (str | Unset): The folder's UUID.
        item_count (int | Unset): The number of resources filed directly into this folder, not a rollup over its
            subtree.
        name (str | Unset): The folder's name, unique among the folders with the same parent and resource type.
        parent_id (str | Unset): The UUID of the folder this one is inside. Null for a root-level folder.
        resource_type (FolderNodeResourceType | Unset): What the folder holds: vm or datastore. A folder only holds its
            own type, and so does everything nested in it.
        updated_at (str | Unset): When the folder was last renamed or moved.
    """

    children: list[FolderNode] | Unset = UNSET
    cluster_id: str | Unset = UNSET
    created_at: str | Unset = UNSET
    id: str | Unset = UNSET
    item_count: int | Unset = UNSET
    name: str | Unset = UNSET
    parent_id: str | Unset = UNSET
    resource_type: FolderNodeResourceType | Unset = UNSET
    updated_at: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        children: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.children, Unset):
            children = []
            for children_item_data in self.children:
                children_item = children_item_data.to_dict()
                children.append(children_item)

        cluster_id = self.cluster_id

        created_at = self.created_at

        id = self.id

        item_count = self.item_count

        name = self.name

        parent_id = self.parent_id

        resource_type: str | Unset = UNSET
        if not isinstance(self.resource_type, Unset):
            resource_type = self.resource_type.value

        updated_at = self.updated_at

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if children is not UNSET:
            field_dict["children"] = children
        if cluster_id is not UNSET:
            field_dict["cluster_id"] = cluster_id
        if created_at is not UNSET:
            field_dict["created_at"] = created_at
        if id is not UNSET:
            field_dict["id"] = id
        if item_count is not UNSET:
            field_dict["item_count"] = item_count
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
        _children = d.pop("children", UNSET)
        children: list[FolderNode] | Unset = UNSET
        if _children is not UNSET:
            children = []
            for children_item_data in _children:
                children_item = FolderNode.from_dict(children_item_data)

                children.append(children_item)

        cluster_id = d.pop("cluster_id", UNSET)

        created_at = d.pop("created_at", UNSET)

        id = d.pop("id", UNSET)

        item_count = d.pop("item_count", UNSET)

        name = d.pop("name", UNSET)

        parent_id = d.pop("parent_id", UNSET)

        _resource_type = d.pop("resource_type", UNSET)
        resource_type: FolderNodeResourceType | Unset
        if isinstance(_resource_type, Unset):
            resource_type = UNSET
        else:
            resource_type = FolderNodeResourceType(_resource_type)

        updated_at = d.pop("updated_at", UNSET)

        folder_node = cls(
            children=children,
            cluster_id=cluster_id,
            created_at=created_at,
            id=id,
            item_count=item_count,
            name=name,
            parent_id=parent_id,
            resource_type=resource_type,
            updated_at=updated_at,
        )

        folder_node.additional_properties = d
        return folder_node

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
