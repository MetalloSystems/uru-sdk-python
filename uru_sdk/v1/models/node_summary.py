from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.node_summary_stats import NodeSummaryStats


T = TypeVar("T", bound="NodeSummary")


@_attrs_define
class NodeSummary:
    """
    Attributes:
        node_id (str | Unset): The UUID of the node.
        stats (NodeSummaryStats | Unset): Maps a metric name to what it did over the window.
    """

    node_id: str | Unset = UNSET
    stats: NodeSummaryStats | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        node_id = self.node_id

        stats: dict[str, Any] | Unset = UNSET
        if not isinstance(self.stats, Unset):
            stats = self.stats.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if node_id is not UNSET:
            field_dict["node_id"] = node_id
        if stats is not UNSET:
            field_dict["stats"] = stats

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.node_summary_stats import NodeSummaryStats

        d = dict(src_dict)
        node_id = d.pop("node_id", UNSET)

        _stats = d.pop("stats", UNSET)
        stats: NodeSummaryStats | Unset
        if isinstance(_stats, Unset):
            stats = UNSET
        else:
            stats = NodeSummaryStats.from_dict(_stats)

        node_summary = cls(
            node_id=node_id,
            stats=stats,
        )

        node_summary.additional_properties = d
        return node_summary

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
