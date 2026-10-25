from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.metric_point import MetricPoint
    from ..models.metric_series_labels import MetricSeriesLabels


T = TypeVar("T", bound="MetricSeries")


@_attrs_define
class MetricSeries:
    """
    Attributes:
        labels (MetricSeriesLabels | Unset): Tell apart series of the same name, for example the device or interface
            they belong to. Omitted when the metric has one series.
        name (str | Unset): The name of the metric, for example cpu_ratio.
        points (list[MetricPoint] | Unset): The samples, oldest first. At most one per step of the window: a step with
            no sample is left out.
    """

    labels: MetricSeriesLabels | Unset = UNSET
    name: str | Unset = UNSET
    points: list[MetricPoint] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        labels: dict[str, Any] | Unset = UNSET
        if not isinstance(self.labels, Unset):
            labels = self.labels.to_dict()

        name = self.name

        points: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.points, Unset):
            points = []
            for points_item_data in self.points:
                points_item = points_item_data.to_dict()
                points.append(points_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if labels is not UNSET:
            field_dict["labels"] = labels
        if name is not UNSET:
            field_dict["name"] = name
        if points is not UNSET:
            field_dict["points"] = points

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.metric_point import MetricPoint
        from ..models.metric_series_labels import MetricSeriesLabels

        d = dict(src_dict)
        _labels = d.pop("labels", UNSET)
        labels: MetricSeriesLabels | Unset
        if isinstance(_labels, Unset):
            labels = UNSET
        else:
            labels = MetricSeriesLabels.from_dict(_labels)

        name = d.pop("name", UNSET)

        _points = d.pop("points", UNSET)
        points: list[MetricPoint] | Unset = UNSET
        if _points is not UNSET:
            points = []
            for points_item_data in _points:
                points_item = MetricPoint.from_dict(points_item_data)

                points.append(points_item)

        metric_series = cls(
            labels=labels,
            name=name,
            points=points,
        )

        metric_series.additional_properties = d
        return metric_series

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
