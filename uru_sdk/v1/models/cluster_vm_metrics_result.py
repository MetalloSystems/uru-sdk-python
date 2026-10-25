from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.vm_metrics import VMMetrics


T = TypeVar("T", bound="ClusterVMMetricsResult")


@_attrs_define
class ClusterVMMetricsResult:
    """
    Attributes:
        end (str | Unset): The end of the window shared by every VM.
        id (str | Unset): The UUID of the cluster.
        start (str | Unset): The start of the window shared by every VM.
        step_seconds (int | Unset): The time between two points of a series, in seconds.
        vms (list[VMMetrics] | Unset): Has one entry per VM asked for that the caller may see.
    """

    end: str | Unset = UNSET
    id: str | Unset = UNSET
    start: str | Unset = UNSET
    step_seconds: int | Unset = UNSET
    vms: list[VMMetrics] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        end = self.end

        id = self.id

        start = self.start

        step_seconds = self.step_seconds

        vms: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.vms, Unset):
            vms = []
            for vms_item_data in self.vms:
                vms_item = vms_item_data.to_dict()
                vms.append(vms_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if end is not UNSET:
            field_dict["end"] = end
        if id is not UNSET:
            field_dict["id"] = id
        if start is not UNSET:
            field_dict["start"] = start
        if step_seconds is not UNSET:
            field_dict["step_seconds"] = step_seconds
        if vms is not UNSET:
            field_dict["vms"] = vms

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.vm_metrics import VMMetrics

        d = dict(src_dict)
        end = d.pop("end", UNSET)

        id = d.pop("id", UNSET)

        start = d.pop("start", UNSET)

        step_seconds = d.pop("step_seconds", UNSET)

        _vms = d.pop("vms", UNSET)
        vms: list[VMMetrics] | Unset = UNSET
        if _vms is not UNSET:
            vms = []
            for vms_item_data in _vms:
                vms_item = VMMetrics.from_dict(vms_item_data)

                vms.append(vms_item)

        cluster_vm_metrics_result = cls(
            end=end,
            id=id,
            start=start,
            step_seconds=step_seconds,
            vms=vms,
        )

        cluster_vm_metrics_result.additional_properties = d
        return cluster_vm_metrics_result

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
