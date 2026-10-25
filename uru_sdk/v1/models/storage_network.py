from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.storage_path import StoragePath


T = TypeVar("T", bound="StorageNetwork")


@_attrs_define
class StorageNetwork:
    """The saved storage network: the paths nodes reach iSCSI targets over.

    Attributes:
        cluster_id (str | Unset): The UUID of the cluster the storage network belongs to.
        paths (list[StoragePath] | Unset): The network's paths, path 1 first.
        updated_at (str | Unset): Omitted while the cluster has never saved one.
    """

    cluster_id: str | Unset = UNSET
    paths: list[StoragePath] | Unset = UNSET
    updated_at: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        cluster_id = self.cluster_id

        paths: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.paths, Unset):
            paths = []
            for paths_item_data in self.paths:
                paths_item = paths_item_data.to_dict()
                paths.append(paths_item)

        updated_at = self.updated_at

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if cluster_id is not UNSET:
            field_dict["cluster_id"] = cluster_id
        if paths is not UNSET:
            field_dict["paths"] = paths
        if updated_at is not UNSET:
            field_dict["updated_at"] = updated_at

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.storage_path import StoragePath

        d = dict(src_dict)
        cluster_id = d.pop("cluster_id", UNSET)

        _paths = d.pop("paths", UNSET)
        paths: list[StoragePath] | Unset = UNSET
        if _paths is not UNSET:
            paths = []
            for paths_item_data in _paths:
                paths_item = StoragePath.from_dict(paths_item_data)

                paths.append(paths_item)

        updated_at = d.pop("updated_at", UNSET)

        storage_network = cls(
            cluster_id=cluster_id,
            paths=paths,
            updated_at=updated_at,
        )

        storage_network.additional_properties = d
        return storage_network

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
