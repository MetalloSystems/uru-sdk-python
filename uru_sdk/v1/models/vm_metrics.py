from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.metric_series import MetricSeries


T = TypeVar("T", bound="VMMetrics")


@_attrs_define
class VMMetrics:
    """
    Attributes:
        name (str | Unset): The VM's name.
        node_id (str | Unset): The UUID of the node the VM runs on now.
        series (list[MetricSeries] | Unset): The VM's metrics in the window.
        vm_id (str | Unset): The UUID of the VM.
    """

    name: str | Unset = UNSET
    node_id: str | Unset = UNSET
    series: list[MetricSeries] | Unset = UNSET
    vm_id: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        node_id = self.node_id

        series: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.series, Unset):
            series = []
            for series_item_data in self.series:
                series_item = series_item_data.to_dict()
                series.append(series_item)

        vm_id = self.vm_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if name is not UNSET:
            field_dict["name"] = name
        if node_id is not UNSET:
            field_dict["node_id"] = node_id
        if series is not UNSET:
            field_dict["series"] = series
        if vm_id is not UNSET:
            field_dict["vm_id"] = vm_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.metric_series import MetricSeries

        d = dict(src_dict)
        name = d.pop("name", UNSET)

        node_id = d.pop("node_id", UNSET)

        _series = d.pop("series", UNSET)
        series: list[MetricSeries] | Unset = UNSET
        if _series is not UNSET:
            series = []
            for series_item_data in _series:
                series_item = MetricSeries.from_dict(series_item_data)

                series.append(series_item)

        vm_id = d.pop("vm_id", UNSET)

        vm_metrics = cls(
            name=name,
            node_id=node_id,
            series=series,
            vm_id=vm_id,
        )

        vm_metrics.additional_properties = d
        return vm_metrics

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
