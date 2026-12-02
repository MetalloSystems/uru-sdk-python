from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="UsageThresholds")


@_attrs_define
class UsageThresholds:
    """The limits the idle and oversized verdicts use.

    Attributes:
        at_cpu_limit_ratio (float | Unset): A VM is held at its CPU limit when its p95 CPU use, as a share of what its
            CPU limit lets it use (0 to 1), is at least this.
        idle_cpu_ratio (float | Unset): A VM is idle only when its p95 CPU use, as a share of its vCPUs (0 to 1), is
            under this.
        idle_disk_io_bytes_per_second (float | Unset): A VM is idle only when also its average disk traffic (read plus
            write), in bytes per second, is under this.
        idle_network_bytes_per_second (float | Unset): A VM is idle only when also its average network traffic (receive
            plus transmit), in bytes per second, is under this.
        memory_advice_step_mb (int | Unset): The step in MiB that memory advice is rounded up to a multiple of.
        min_coverage (float | Unset): The share of the window (0 to 1) a VM must have reported in before any verdict is
            given about it.
        min_oversized_memory_mb (int | Unset): The lowest memory advice, in MiB. Advice never goes below it.
        oversized_cpu_ratio (float | Unset): A VM's vCPUs are oversized when its p95 CPU use, as a share of its vCPUs (0
            to 1), is under this and it has more than one vCPU.
        oversized_memory_ratio (float | Unset): A VM's memory is oversized when its p95 guest memory in use, as a share
            of its allocated memory (0 to 1), is under this.
        target_cpu_ratio (float | Unset): The p95 CPU share (0 to 1) the advised vCPU count would run at.
        target_memory_ratio (float | Unset): The p95 memory share (0 to 1) the advised memory would run at.
    """

    at_cpu_limit_ratio: float | Unset = UNSET
    idle_cpu_ratio: float | Unset = UNSET
    idle_disk_io_bytes_per_second: float | Unset = UNSET
    idle_network_bytes_per_second: float | Unset = UNSET
    memory_advice_step_mb: int | Unset = UNSET
    min_coverage: float | Unset = UNSET
    min_oversized_memory_mb: int | Unset = UNSET
    oversized_cpu_ratio: float | Unset = UNSET
    oversized_memory_ratio: float | Unset = UNSET
    target_cpu_ratio: float | Unset = UNSET
    target_memory_ratio: float | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        at_cpu_limit_ratio = self.at_cpu_limit_ratio

        idle_cpu_ratio = self.idle_cpu_ratio

        idle_disk_io_bytes_per_second = self.idle_disk_io_bytes_per_second

        idle_network_bytes_per_second = self.idle_network_bytes_per_second

        memory_advice_step_mb = self.memory_advice_step_mb

        min_coverage = self.min_coverage

        min_oversized_memory_mb = self.min_oversized_memory_mb

        oversized_cpu_ratio = self.oversized_cpu_ratio

        oversized_memory_ratio = self.oversized_memory_ratio

        target_cpu_ratio = self.target_cpu_ratio

        target_memory_ratio = self.target_memory_ratio

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if at_cpu_limit_ratio is not UNSET:
            field_dict["at_cpu_limit_ratio"] = at_cpu_limit_ratio
        if idle_cpu_ratio is not UNSET:
            field_dict["idle_cpu_ratio"] = idle_cpu_ratio
        if idle_disk_io_bytes_per_second is not UNSET:
            field_dict["idle_disk_io_bytes_per_second"] = idle_disk_io_bytes_per_second
        if idle_network_bytes_per_second is not UNSET:
            field_dict["idle_network_bytes_per_second"] = idle_network_bytes_per_second
        if memory_advice_step_mb is not UNSET:
            field_dict["memory_advice_step_mb"] = memory_advice_step_mb
        if min_coverage is not UNSET:
            field_dict["min_coverage"] = min_coverage
        if min_oversized_memory_mb is not UNSET:
            field_dict["min_oversized_memory_mb"] = min_oversized_memory_mb
        if oversized_cpu_ratio is not UNSET:
            field_dict["oversized_cpu_ratio"] = oversized_cpu_ratio
        if oversized_memory_ratio is not UNSET:
            field_dict["oversized_memory_ratio"] = oversized_memory_ratio
        if target_cpu_ratio is not UNSET:
            field_dict["target_cpu_ratio"] = target_cpu_ratio
        if target_memory_ratio is not UNSET:
            field_dict["target_memory_ratio"] = target_memory_ratio

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        at_cpu_limit_ratio = d.pop("at_cpu_limit_ratio", UNSET)

        idle_cpu_ratio = d.pop("idle_cpu_ratio", UNSET)

        idle_disk_io_bytes_per_second = d.pop("idle_disk_io_bytes_per_second", UNSET)

        idle_network_bytes_per_second = d.pop("idle_network_bytes_per_second", UNSET)

        memory_advice_step_mb = d.pop("memory_advice_step_mb", UNSET)

        min_coverage = d.pop("min_coverage", UNSET)

        min_oversized_memory_mb = d.pop("min_oversized_memory_mb", UNSET)

        oversized_cpu_ratio = d.pop("oversized_cpu_ratio", UNSET)

        oversized_memory_ratio = d.pop("oversized_memory_ratio", UNSET)

        target_cpu_ratio = d.pop("target_cpu_ratio", UNSET)

        target_memory_ratio = d.pop("target_memory_ratio", UNSET)

        usage_thresholds = cls(
            at_cpu_limit_ratio=at_cpu_limit_ratio,
            idle_cpu_ratio=idle_cpu_ratio,
            idle_disk_io_bytes_per_second=idle_disk_io_bytes_per_second,
            idle_network_bytes_per_second=idle_network_bytes_per_second,
            memory_advice_step_mb=memory_advice_step_mb,
            min_coverage=min_coverage,
            min_oversized_memory_mb=min_oversized_memory_mb,
            oversized_cpu_ratio=oversized_cpu_ratio,
            oversized_memory_ratio=oversized_memory_ratio,
            target_cpu_ratio=target_cpu_ratio,
            target_memory_ratio=target_memory_ratio,
        )

        usage_thresholds.additional_properties = d
        return usage_thresholds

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
