from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.node_op_result import NodeOpResult
    from ..models.storage_network import StorageNetwork


T = TypeVar("T", bound="StorageNetworkResult")


@_attrs_define
class StorageNetworkResult:
    """
    Attributes:
        network (StorageNetwork | Unset): The saved storage network: the paths nodes reach iSCSI targets over.
        nodes (list[NodeOpResult] | Unset): Has one outcome for each node of the cluster the caller reads.
        other_nodes (bool | Unset): True when nodes the caller may not read had an outcome too, left out of nodes.
    """

    network: StorageNetwork | Unset = UNSET
    nodes: list[NodeOpResult] | Unset = UNSET
    other_nodes: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        network: dict[str, Any] | Unset = UNSET
        if not isinstance(self.network, Unset):
            network = self.network.to_dict()

        nodes: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.nodes, Unset):
            nodes = []
            for nodes_item_data in self.nodes:
                nodes_item = nodes_item_data.to_dict()
                nodes.append(nodes_item)

        other_nodes = self.other_nodes

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if network is not UNSET:
            field_dict["network"] = network
        if nodes is not UNSET:
            field_dict["nodes"] = nodes
        if other_nodes is not UNSET:
            field_dict["other_nodes"] = other_nodes

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.node_op_result import NodeOpResult
        from ..models.storage_network import StorageNetwork

        d = dict(src_dict)
        _network = d.pop("network", UNSET)
        network: StorageNetwork | Unset
        if isinstance(_network, Unset):
            network = UNSET
        else:
            network = StorageNetwork.from_dict(_network)

        _nodes = d.pop("nodes", UNSET)
        nodes: list[NodeOpResult] | Unset = UNSET
        if _nodes is not UNSET:
            nodes = []
            for nodes_item_data in _nodes:
                nodes_item = NodeOpResult.from_dict(nodes_item_data)

                nodes.append(nodes_item)

        other_nodes = d.pop("other_nodes", UNSET)

        storage_network_result = cls(
            network=network,
            nodes=nodes,
            other_nodes=other_nodes,
        )

        storage_network_result.additional_properties = d
        return storage_network_result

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
