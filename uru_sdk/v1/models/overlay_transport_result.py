from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.node_op_result import NodeOpResult
    from ..models.overlay_transport import OverlayTransport


T = TypeVar("T", bound="OverlayTransportResult")


@_attrs_define
class OverlayTransportResult:
    """
    Attributes:
        nodes (list[NodeOpResult] | Unset): Has one outcome for each node of the cluster the caller reads.
        other_nodes (bool | Unset): True when nodes the caller may not read had an outcome too, left out of nodes.
        transport (OverlayTransport | Unset): The saved overlay transport: where each node's tunnel endpoint lives and
            how it is addressed.
    """

    nodes: list[NodeOpResult] | Unset = UNSET
    other_nodes: bool | Unset = UNSET
    transport: OverlayTransport | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        nodes: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.nodes, Unset):
            nodes = []
            for nodes_item_data in self.nodes:
                nodes_item = nodes_item_data.to_dict()
                nodes.append(nodes_item)

        other_nodes = self.other_nodes

        transport: dict[str, Any] | Unset = UNSET
        if not isinstance(self.transport, Unset):
            transport = self.transport.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if nodes is not UNSET:
            field_dict["nodes"] = nodes
        if other_nodes is not UNSET:
            field_dict["other_nodes"] = other_nodes
        if transport is not UNSET:
            field_dict["transport"] = transport

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.node_op_result import NodeOpResult
        from ..models.overlay_transport import OverlayTransport

        d = dict(src_dict)
        _nodes = d.pop("nodes", UNSET)
        nodes: list[NodeOpResult] | Unset = UNSET
        if _nodes is not UNSET:
            nodes = []
            for nodes_item_data in _nodes:
                nodes_item = NodeOpResult.from_dict(nodes_item_data)

                nodes.append(nodes_item)

        other_nodes = d.pop("other_nodes", UNSET)

        _transport = d.pop("transport", UNSET)
        transport: OverlayTransport | Unset
        if isinstance(_transport, Unset):
            transport = UNSET
        else:
            transport = OverlayTransport.from_dict(_transport)

        overlay_transport_result = cls(
            nodes=nodes,
            other_nodes=other_nodes,
            transport=transport,
        )

        overlay_transport_result.additional_properties = d
        return overlay_transport_result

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
