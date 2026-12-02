from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.cluster_access import ClusterAccess
from ..types import UNSET, Unset

T = TypeVar("T", bound="Cluster")


@_attrs_define
class Cluster:
    """
    Attributes:
        access (ClusterAccess | Unset): path for a cluster the caller does not read but sees because something it reads
            is in it: only its id and name are given. Absent otherwise.
        color (str | Unset): The palette name the UI draws the cluster in, such as red or teal-soft. Empty means the
            default.
        created_at (str | Unset): When the cluster was created.
        description (str | Unset): Free text about the cluster. Empty when none was set.
        id (str | Unset): The cluster's UUID.
        name (str | Unset): The cluster's display name, 1 to 64 characters and unique.
    """

    access: ClusterAccess | Unset = UNSET
    color: str | Unset = UNSET
    created_at: str | Unset = UNSET
    description: str | Unset = UNSET
    id: str | Unset = UNSET
    name: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        access: str | Unset = UNSET
        if not isinstance(self.access, Unset):
            access = self.access.value

        color = self.color

        created_at = self.created_at

        description = self.description

        id = self.id

        name = self.name

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if access is not UNSET:
            field_dict["access"] = access
        if color is not UNSET:
            field_dict["color"] = color
        if created_at is not UNSET:
            field_dict["created_at"] = created_at
        if description is not UNSET:
            field_dict["description"] = description
        if id is not UNSET:
            field_dict["id"] = id
        if name is not UNSET:
            field_dict["name"] = name

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _access = d.pop("access", UNSET)
        access: ClusterAccess | Unset
        if isinstance(_access, Unset):
            access = UNSET
        else:
            access = ClusterAccess(_access)

        color = d.pop("color", UNSET)

        created_at = d.pop("created_at", UNSET)

        description = d.pop("description", UNSET)

        id = d.pop("id", UNSET)

        name = d.pop("name", UNSET)

        cluster = cls(
            access=access,
            color=color,
            created_at=created_at,
            description=description,
            id=id,
            name=name,
        )

        cluster.additional_properties = d
        return cluster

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
