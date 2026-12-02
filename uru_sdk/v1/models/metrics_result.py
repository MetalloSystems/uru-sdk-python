from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.metric_series import MetricSeries


T = TypeVar("T", bound="MetricsResult")


@_attrs_define
class MetricsResult:
    """
    Attributes:
        end (str | Unset): The end of the window the series cover.
        id (str | Unset): The UUID of the VM or node the metrics belong to.
        other_nodes (bool | Unset): True when a cluster's per-node series leave out nodes the caller may not read. The
            cluster's totals still cover them.
        series (list[MetricSeries] | Unset): The metrics found in the window, one per name and label set.
        start (str | Unset): The start of the window the series cover.
        step_seconds (int | Unset): The time between two points of a series, in seconds.
    """

    end: str | Unset = UNSET
    id: str | Unset = UNSET
    other_nodes: bool | Unset = UNSET
    series: list[MetricSeries] | Unset = UNSET
    start: str | Unset = UNSET
    step_seconds: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        end = self.end

        id = self.id

        other_nodes = self.other_nodes

        series: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.series, Unset):
            series = []
            for series_item_data in self.series:
                series_item = series_item_data.to_dict()
                series.append(series_item)

        start = self.start

        step_seconds = self.step_seconds

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if end is not UNSET:
            field_dict["end"] = end
        if id is not UNSET:
            field_dict["id"] = id
        if other_nodes is not UNSET:
            field_dict["other_nodes"] = other_nodes
        if series is not UNSET:
            field_dict["series"] = series
        if start is not UNSET:
            field_dict["start"] = start
        if step_seconds is not UNSET:
            field_dict["step_seconds"] = step_seconds

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.metric_series import MetricSeries

        d = dict(src_dict)
        end = d.pop("end", UNSET)

        id = d.pop("id", UNSET)

        other_nodes = d.pop("other_nodes", UNSET)

        _series = d.pop("series", UNSET)
        series: list[MetricSeries] | Unset = UNSET
        if _series is not UNSET:
            series = []
            for series_item_data in _series:
                series_item = MetricSeries.from_dict(series_item_data)

                series.append(series_item)

        start = d.pop("start", UNSET)

        step_seconds = d.pop("step_seconds", UNSET)

        metrics_result = cls(
            end=end,
            id=id,
            other_nodes=other_nodes,
            series=series,
            start=start,
            step_seconds=step_seconds,
        )

        metrics_result.additional_properties = d
        return metrics_result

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
