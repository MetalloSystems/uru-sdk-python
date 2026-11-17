from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.usage_thresholds import UsageThresholds
    from ..models.vm_usage import VMUsage


T = TypeVar("T", bound="VMUsageReport")


@_attrs_define
class VMUsageReport:
    """
    Attributes:
        at_cpu_limit_vms (int | Unset): How many of the vms the caller may see spent the window at their CPU limit.
        cluster_id (str | Unset): The UUID of the cluster the report covers.
        end (str | Unset): The end of the window.
        idle_vms (int | Unset): How many of the vms the caller may see are idle.
        insufficient_data_vms (int | Unset): How many of the vms the caller may see have too little data for a verdict.
        matched_vms (int | Unset): How many of them match the include filter. vms lists at most limit of them.
        oversized_vms (int | Unset): How many of the vms the caller may see have oversized vCPUs or memory.
        start (str | Unset): The start of the window.
        step_seconds (int | Unset): The resolution the statistics are sampled at, in seconds. Peaks shorter than this
            are smoothed away.
        thresholds (UsageThresholds | Unset): The limits the idle and oversized verdicts use.
        total_vms (int | Unset): How many vms of the cluster the caller may see. System vms are not counted.
        vms (list[VMUsage] | Unset): The matching vms, highest of the sort_by resource first, at most limit of them. A
            VM with no data for that resource comes last.
    """

    at_cpu_limit_vms: int | Unset = UNSET
    cluster_id: str | Unset = UNSET
    end: str | Unset = UNSET
    idle_vms: int | Unset = UNSET
    insufficient_data_vms: int | Unset = UNSET
    matched_vms: int | Unset = UNSET
    oversized_vms: int | Unset = UNSET
    start: str | Unset = UNSET
    step_seconds: int | Unset = UNSET
    thresholds: UsageThresholds | Unset = UNSET
    total_vms: int | Unset = UNSET
    vms: list[VMUsage] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        at_cpu_limit_vms = self.at_cpu_limit_vms

        cluster_id = self.cluster_id

        end = self.end

        idle_vms = self.idle_vms

        insufficient_data_vms = self.insufficient_data_vms

        matched_vms = self.matched_vms

        oversized_vms = self.oversized_vms

        start = self.start

        step_seconds = self.step_seconds

        thresholds: dict[str, Any] | Unset = UNSET
        if not isinstance(self.thresholds, Unset):
            thresholds = self.thresholds.to_dict()

        total_vms = self.total_vms

        vms: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.vms, Unset):
            vms = []
            for vms_item_data in self.vms:
                vms_item = vms_item_data.to_dict()
                vms.append(vms_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if at_cpu_limit_vms is not UNSET:
            field_dict["at_cpu_limit_vms"] = at_cpu_limit_vms
        if cluster_id is not UNSET:
            field_dict["cluster_id"] = cluster_id
        if end is not UNSET:
            field_dict["end"] = end
        if idle_vms is not UNSET:
            field_dict["idle_vms"] = idle_vms
        if insufficient_data_vms is not UNSET:
            field_dict["insufficient_data_vms"] = insufficient_data_vms
        if matched_vms is not UNSET:
            field_dict["matched_vms"] = matched_vms
        if oversized_vms is not UNSET:
            field_dict["oversized_vms"] = oversized_vms
        if start is not UNSET:
            field_dict["start"] = start
        if step_seconds is not UNSET:
            field_dict["step_seconds"] = step_seconds
        if thresholds is not UNSET:
            field_dict["thresholds"] = thresholds
        if total_vms is not UNSET:
            field_dict["total_vms"] = total_vms
        if vms is not UNSET:
            field_dict["vms"] = vms

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.usage_thresholds import UsageThresholds
        from ..models.vm_usage import VMUsage

        d = dict(src_dict)
        at_cpu_limit_vms = d.pop("at_cpu_limit_vms", UNSET)

        cluster_id = d.pop("cluster_id", UNSET)

        end = d.pop("end", UNSET)

        idle_vms = d.pop("idle_vms", UNSET)

        insufficient_data_vms = d.pop("insufficient_data_vms", UNSET)

        matched_vms = d.pop("matched_vms", UNSET)

        oversized_vms = d.pop("oversized_vms", UNSET)

        start = d.pop("start", UNSET)

        step_seconds = d.pop("step_seconds", UNSET)

        _thresholds = d.pop("thresholds", UNSET)
        thresholds: UsageThresholds | Unset
        if isinstance(_thresholds, Unset):
            thresholds = UNSET
        else:
            thresholds = UsageThresholds.from_dict(_thresholds)

        total_vms = d.pop("total_vms", UNSET)

        _vms = d.pop("vms", UNSET)
        vms: list[VMUsage] | Unset = UNSET
        if _vms is not UNSET:
            vms = []
            for vms_item_data in _vms:
                vms_item = VMUsage.from_dict(vms_item_data)

                vms.append(vms_item)

        vm_usage_report = cls(
            at_cpu_limit_vms=at_cpu_limit_vms,
            cluster_id=cluster_id,
            end=end,
            idle_vms=idle_vms,
            insufficient_data_vms=insufficient_data_vms,
            matched_vms=matched_vms,
            oversized_vms=oversized_vms,
            start=start,
            step_seconds=step_seconds,
            thresholds=thresholds,
            total_vms=total_vms,
            vms=vms,
        )

        vm_usage_report.additional_properties = d
        return vm_usage_report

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
