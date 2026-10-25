from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.set_storage_path_request import SetStoragePathRequest


T = TypeVar("T", bound="SetStorageNetworkRequest")


@_attrs_define
class SetStorageNetworkRequest:
    """
    Attributes:
        paths (list[SetStoragePathRequest]): The network's paths: 1 or 2, path 1 first. A single path removes a second
            one.
    """

    paths: list[SetStoragePathRequest]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        paths = []
        for paths_item_data in self.paths:
            paths_item = paths_item_data.to_dict()
            paths.append(paths_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "paths": paths,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.set_storage_path_request import SetStoragePathRequest

        d = dict(src_dict)
        paths = []
        _paths = d.pop("paths")
        for paths_item_data in _paths:
            paths_item = SetStoragePathRequest.from_dict(paths_item_data)

            paths.append(paths_item)

        set_storage_network_request = cls(
            paths=paths,
        )

        set_storage_network_request.additional_properties = d
        return set_storage_network_request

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
