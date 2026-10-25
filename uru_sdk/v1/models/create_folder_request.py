from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.create_folder_request_resource_type import CreateFolderRequestResourceType
from ..types import UNSET, Unset

T = TypeVar("T", bound="CreateFolderRequest")


@_attrs_define
class CreateFolderRequest:
    """
    Attributes:
        cluster_id (str): The UUID of the cluster the folder belongs to.
        name (str): The folder's display name, 1 to 100 characters.
        resource_type (CreateFolderRequestResourceType): What the folder holds: vm or datastore.
        parent_id (str | Unset): The UUID of the folder to create this one inside. Null or omitted creates it at the
            root. The parent must have the same resource_type and cluster_id.
    """

    cluster_id: str
    name: str
    resource_type: CreateFolderRequestResourceType
    parent_id: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        cluster_id = self.cluster_id

        name = self.name

        resource_type = self.resource_type.value

        parent_id = self.parent_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "cluster_id": cluster_id,
                "name": name,
                "resource_type": resource_type,
            }
        )
        if parent_id is not UNSET:
            field_dict["parent_id"] = parent_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        cluster_id = d.pop("cluster_id")

        name = d.pop("name")

        resource_type = CreateFolderRequestResourceType(d.pop("resource_type"))

        parent_id = d.pop("parent_id", UNSET)

        create_folder_request = cls(
            cluster_id=cluster_id,
            name=name,
            resource_type=resource_type,
            parent_id=parent_id,
        )

        create_folder_request.additional_properties = d
        return create_folder_request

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
