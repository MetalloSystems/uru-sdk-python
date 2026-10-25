from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.summary_stat import SummaryStat


T = TypeVar("T", bound="NodeSummaryStats")


@_attrs_define
class NodeSummaryStats:
    """Maps a metric name to what it did over the window."""

    additional_properties: dict[str, SummaryStat] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:

        field_dict: dict[str, Any] = {}
        for prop_name, prop in self.additional_properties.items():
            field_dict[prop_name] = prop.to_dict()

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.summary_stat import SummaryStat

        d = dict(src_dict)
        node_summary_stats = cls()

        additional_properties = {}
        for prop_name, prop_dict in d.items():
            additional_property = SummaryStat.from_dict(prop_dict)

            additional_properties[prop_name] = additional_property

        node_summary_stats.additional_properties = additional_properties
        return node_summary_stats

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> SummaryStat:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: SummaryStat) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
