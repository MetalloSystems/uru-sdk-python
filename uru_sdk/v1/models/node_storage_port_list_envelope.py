from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.node_storage_port_info import NodeStoragePortInfo


T = TypeVar("T", bound="NodeStoragePortListEnvelope")


@_attrs_define
class NodeStoragePortListEnvelope:
    """
    Attributes:
        data (list[NodeStoragePortInfo] | Unset): The rows of the nodes the caller reads.
        other_nodes (bool | Unset): True when the cluster has nodes the caller may not read, left out of data.
    """

    data: list[NodeStoragePortInfo] | Unset = UNSET
    other_nodes: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        data: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.data, Unset):
            data = []
            for data_item_data in self.data:
                data_item = data_item_data.to_dict()
                data.append(data_item)

        other_nodes = self.other_nodes

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if data is not UNSET:
            field_dict["data"] = data
        if other_nodes is not UNSET:
            field_dict["other_nodes"] = other_nodes

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.node_storage_port_info import NodeStoragePortInfo

        d = dict(src_dict)
        _data = d.pop("data", UNSET)
        data: list[NodeStoragePortInfo] | Unset = UNSET
        if _data is not UNSET:
            data = []
            for data_item_data in _data:
                data_item = NodeStoragePortInfo.from_dict(data_item_data)

                data.append(data_item)

        other_nodes = d.pop("other_nodes", UNSET)

        node_storage_port_list_envelope = cls(
            data=data,
            other_nodes=other_nodes,
        )

        node_storage_port_list_envelope.additional_properties = d
        return node_storage_port_list_envelope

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
