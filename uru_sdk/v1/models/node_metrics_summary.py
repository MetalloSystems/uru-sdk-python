from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.node_summary import NodeSummary


T = TypeVar("T", bound="NodeMetricsSummary")


@_attrs_define
class NodeMetricsSummary:
    """
    Attributes:
        end (str | Unset): The end of the window shared by every node.
        id (str | Unset): The UUID of the cluster.
        nodes (list[NodeSummary] | Unset): Has one row for each node of the cluster the caller reads.
        other_nodes (bool | Unset): True when the cluster has nodes the caller may not read, left out of nodes.
        start (str | Unset): The start of the window shared by every node.
    """

    end: str | Unset = UNSET
    id: str | Unset = UNSET
    nodes: list[NodeSummary] | Unset = UNSET
    other_nodes: bool | Unset = UNSET
    start: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        end = self.end

        id = self.id

        nodes: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.nodes, Unset):
            nodes = []
            for nodes_item_data in self.nodes:
                nodes_item = nodes_item_data.to_dict()
                nodes.append(nodes_item)

        other_nodes = self.other_nodes

        start = self.start

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if end is not UNSET:
            field_dict["end"] = end
        if id is not UNSET:
            field_dict["id"] = id
        if nodes is not UNSET:
            field_dict["nodes"] = nodes
        if other_nodes is not UNSET:
            field_dict["other_nodes"] = other_nodes
        if start is not UNSET:
            field_dict["start"] = start

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.node_summary import NodeSummary

        d = dict(src_dict)
        end = d.pop("end", UNSET)

        id = d.pop("id", UNSET)

        _nodes = d.pop("nodes", UNSET)
        nodes: list[NodeSummary] | Unset = UNSET
        if _nodes is not UNSET:
            nodes = []
            for nodes_item_data in _nodes:
                nodes_item = NodeSummary.from_dict(nodes_item_data)

                nodes.append(nodes_item)

        other_nodes = d.pop("other_nodes", UNSET)

        start = d.pop("start", UNSET)

        node_metrics_summary = cls(
            end=end,
            id=id,
            nodes=nodes,
            other_nodes=other_nodes,
            start=start,
        )

        node_metrics_summary.additional_properties = d
        return node_metrics_summary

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
