from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.vm_usage_status import VMUsageStatus
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.sizing_advice import SizingAdvice
    from ..models.usage_stat import UsageStat


T = TypeVar("T", bound="VMUsage")


@_attrs_define
class VMUsage:
    """
    Attributes:
        advice (SizingAdvice | Unset): An advisory resize for an oversized VM. Omitted when nothing is oversized.
        at_cpu_limit (bool | Unset): True when the VM is running and spent the window at its CPU limit, so it may need
            more CPU than the limit lets it use. See thresholds.at_cpu_limit_ratio. Such a VM is never idle or CPU-
            oversized: its use shows its limit, not what it needs.
        coverage (float | Unset): The share of the window (0 to 1) the VM reported usage in. A VM created or started
            part-way through has less than 1.
        cpu_limit_mhz (int | Unset): The most CPU the whole VM may use now, in MHz of its node's CPU clock. Omitted for
            a VM with no limit.
        cpu_limit_ratio (UsageStat | Unset): The CPU time the VM cost its node, as a share of what its CPU limit lets it
            use (0 to 1, where 1 is at the limit), summarized as avg, p95 and max. It is read against the limit and the node
            the VM has now. Omitted without a limit, with a limit its vCPUs could not reach anyway, while its node has not
            reported its CPU clock, or with no data.
        cpu_ratio (UsageStat | Unset): The CPU time the VM cost its node, as a share of what its CPU limit lets it use
            (0 to 1, where 1 is at the limit), summarized as avg, p95 and max. It is read against the limit and the node the
            VM has now. Omitted without a limit, with a limit its vCPUs could not reach anyway, while its node has not
            reported its CPU clock, or with no data.
        disk_allocated_bytes (float | Unset): The host storage the VM's disks take now, in bytes, over all disks.
            Omitted for disks the hypervisor cannot measure, such as network-backed ones.
        disk_capacity_bytes (float | Unset): The total size of the VM's disks as the guest sees it, in bytes. The space
            used inside the guest's file systems is not measured.
        disk_io_bytes_per_second (UsageStat | Unset): The CPU time the VM cost its node, as a share of what its CPU
            limit lets it use (0 to 1, where 1 is at the limit), summarized as avg, p95 and max. It is read against the
            limit and the node the VM has now. Omitted without a limit, with a limit its vCPUs could not reach anyway, while
            its node has not reported its CPU clock, or with no data.
        idle (bool | Unset): True when the VM is running and used almost nothing over the window. See the idle_*
            thresholds.
        insufficient_data (bool | Unset): True when the VM reported in too little of the window (see
            thresholds.min_coverage) or not at all. No idle or oversized verdict is given then, and its figures, if any,
            should be read with care.
        memory_mb (int | Unset): The memory allocated to the VM, in MiB.
        memory_used_bytes (UsageStat | Unset): The CPU time the VM cost its node, as a share of what its CPU limit lets
            it use (0 to 1, where 1 is at the limit), summarized as avg, p95 and max. It is read against the limit and the
            node the VM has now. Omitted without a limit, with a limit its vCPUs could not reach anyway, while its node has
            not reported its CPU clock, or with no data.
        name (str | Unset): The VM's name.
        network_bytes_per_second (UsageStat | Unset): The CPU time the VM cost its node, as a share of what its CPU
            limit lets it use (0 to 1, where 1 is at the limit), summarized as avg, p95 and max. It is read against the
            limit and the node the VM has now. Omitted without a limit, with a limit its vCPUs could not reach anyway, while
            its node has not reported its CPU clock, or with no data.
        node_id (str | Unset): The UUID of the node the VM is placed on now.
        oversized_cpu (bool | Unset): True when the VM is running and its vCPUs are more than it needed. See
            thresholds.oversized_cpu_ratio.
        oversized_memory (bool | Unset): True when the VM is running and its memory is more than it used. See
            thresholds.oversized_memory_ratio. Never true when guest memory is not measurable.
        status (VMUsageStatus | Unset): The VM's power status now. Only a running VM is judged idle or oversized.
        vcpus (int | Unset): The number of vCPUs allocated to the VM.
        vm_id (str | Unset): The UUID of the VM.
    """

    advice: SizingAdvice | Unset = UNSET
    at_cpu_limit: bool | Unset = UNSET
    coverage: float | Unset = UNSET
    cpu_limit_mhz: int | Unset = UNSET
    cpu_limit_ratio: UsageStat | Unset = UNSET
    cpu_ratio: UsageStat | Unset = UNSET
    disk_allocated_bytes: float | Unset = UNSET
    disk_capacity_bytes: float | Unset = UNSET
    disk_io_bytes_per_second: UsageStat | Unset = UNSET
    idle: bool | Unset = UNSET
    insufficient_data: bool | Unset = UNSET
    memory_mb: int | Unset = UNSET
    memory_used_bytes: UsageStat | Unset = UNSET
    name: str | Unset = UNSET
    network_bytes_per_second: UsageStat | Unset = UNSET
    node_id: str | Unset = UNSET
    oversized_cpu: bool | Unset = UNSET
    oversized_memory: bool | Unset = UNSET
    status: VMUsageStatus | Unset = UNSET
    vcpus: int | Unset = UNSET
    vm_id: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        advice: dict[str, Any] | Unset = UNSET
        if not isinstance(self.advice, Unset):
            advice = self.advice.to_dict()

        at_cpu_limit = self.at_cpu_limit

        coverage = self.coverage

        cpu_limit_mhz = self.cpu_limit_mhz

        cpu_limit_ratio: dict[str, Any] | Unset = UNSET
        if not isinstance(self.cpu_limit_ratio, Unset):
            cpu_limit_ratio = self.cpu_limit_ratio.to_dict()

        cpu_ratio: dict[str, Any] | Unset = UNSET
        if not isinstance(self.cpu_ratio, Unset):
            cpu_ratio = self.cpu_ratio.to_dict()

        disk_allocated_bytes = self.disk_allocated_bytes

        disk_capacity_bytes = self.disk_capacity_bytes

        disk_io_bytes_per_second: dict[str, Any] | Unset = UNSET
        if not isinstance(self.disk_io_bytes_per_second, Unset):
            disk_io_bytes_per_second = self.disk_io_bytes_per_second.to_dict()

        idle = self.idle

        insufficient_data = self.insufficient_data

        memory_mb = self.memory_mb

        memory_used_bytes: dict[str, Any] | Unset = UNSET
        if not isinstance(self.memory_used_bytes, Unset):
            memory_used_bytes = self.memory_used_bytes.to_dict()

        name = self.name

        network_bytes_per_second: dict[str, Any] | Unset = UNSET
        if not isinstance(self.network_bytes_per_second, Unset):
            network_bytes_per_second = self.network_bytes_per_second.to_dict()

        node_id = self.node_id

        oversized_cpu = self.oversized_cpu

        oversized_memory = self.oversized_memory

        status: str | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status.value

        vcpus = self.vcpus

        vm_id = self.vm_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if advice is not UNSET:
            field_dict["advice"] = advice
        if at_cpu_limit is not UNSET:
            field_dict["at_cpu_limit"] = at_cpu_limit
        if coverage is not UNSET:
            field_dict["coverage"] = coverage
        if cpu_limit_mhz is not UNSET:
            field_dict["cpu_limit_mhz"] = cpu_limit_mhz
        if cpu_limit_ratio is not UNSET:
            field_dict["cpu_limit_ratio"] = cpu_limit_ratio
        if cpu_ratio is not UNSET:
            field_dict["cpu_ratio"] = cpu_ratio
        if disk_allocated_bytes is not UNSET:
            field_dict["disk_allocated_bytes"] = disk_allocated_bytes
        if disk_capacity_bytes is not UNSET:
            field_dict["disk_capacity_bytes"] = disk_capacity_bytes
        if disk_io_bytes_per_second is not UNSET:
            field_dict["disk_io_bytes_per_second"] = disk_io_bytes_per_second
        if idle is not UNSET:
            field_dict["idle"] = idle
        if insufficient_data is not UNSET:
            field_dict["insufficient_data"] = insufficient_data
        if memory_mb is not UNSET:
            field_dict["memory_mb"] = memory_mb
        if memory_used_bytes is not UNSET:
            field_dict["memory_used_bytes"] = memory_used_bytes
        if name is not UNSET:
            field_dict["name"] = name
        if network_bytes_per_second is not UNSET:
            field_dict["network_bytes_per_second"] = network_bytes_per_second
        if node_id is not UNSET:
            field_dict["node_id"] = node_id
        if oversized_cpu is not UNSET:
            field_dict["oversized_cpu"] = oversized_cpu
        if oversized_memory is not UNSET:
            field_dict["oversized_memory"] = oversized_memory
        if status is not UNSET:
            field_dict["status"] = status
        if vcpus is not UNSET:
            field_dict["vcpus"] = vcpus
        if vm_id is not UNSET:
            field_dict["vm_id"] = vm_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.sizing_advice import SizingAdvice
        from ..models.usage_stat import UsageStat

        d = dict(src_dict)
        _advice = d.pop("advice", UNSET)
        advice: SizingAdvice | Unset
        if isinstance(_advice, Unset):
            advice = UNSET
        else:
            advice = SizingAdvice.from_dict(_advice)

        at_cpu_limit = d.pop("at_cpu_limit", UNSET)

        coverage = d.pop("coverage", UNSET)

        cpu_limit_mhz = d.pop("cpu_limit_mhz", UNSET)

        _cpu_limit_ratio = d.pop("cpu_limit_ratio", UNSET)
        cpu_limit_ratio: UsageStat | Unset
        if isinstance(_cpu_limit_ratio, Unset):
            cpu_limit_ratio = UNSET
        else:
            cpu_limit_ratio = UsageStat.from_dict(_cpu_limit_ratio)

        _cpu_ratio = d.pop("cpu_ratio", UNSET)
        cpu_ratio: UsageStat | Unset
        if isinstance(_cpu_ratio, Unset):
            cpu_ratio = UNSET
        else:
            cpu_ratio = UsageStat.from_dict(_cpu_ratio)

        disk_allocated_bytes = d.pop("disk_allocated_bytes", UNSET)

        disk_capacity_bytes = d.pop("disk_capacity_bytes", UNSET)

        _disk_io_bytes_per_second = d.pop("disk_io_bytes_per_second", UNSET)
        disk_io_bytes_per_second: UsageStat | Unset
        if isinstance(_disk_io_bytes_per_second, Unset):
            disk_io_bytes_per_second = UNSET
        else:
            disk_io_bytes_per_second = UsageStat.from_dict(_disk_io_bytes_per_second)

        idle = d.pop("idle", UNSET)

        insufficient_data = d.pop("insufficient_data", UNSET)

        memory_mb = d.pop("memory_mb", UNSET)

        _memory_used_bytes = d.pop("memory_used_bytes", UNSET)
        memory_used_bytes: UsageStat | Unset
        if isinstance(_memory_used_bytes, Unset):
            memory_used_bytes = UNSET
        else:
            memory_used_bytes = UsageStat.from_dict(_memory_used_bytes)

        name = d.pop("name", UNSET)

        _network_bytes_per_second = d.pop("network_bytes_per_second", UNSET)
        network_bytes_per_second: UsageStat | Unset
        if isinstance(_network_bytes_per_second, Unset):
            network_bytes_per_second = UNSET
        else:
            network_bytes_per_second = UsageStat.from_dict(_network_bytes_per_second)

        node_id = d.pop("node_id", UNSET)

        oversized_cpu = d.pop("oversized_cpu", UNSET)

        oversized_memory = d.pop("oversized_memory", UNSET)

        _status = d.pop("status", UNSET)
        status: VMUsageStatus | Unset
        if isinstance(_status, Unset):
            status = UNSET
        else:
            status = VMUsageStatus(_status)

        vcpus = d.pop("vcpus", UNSET)

        vm_id = d.pop("vm_id", UNSET)

        vm_usage = cls(
            advice=advice,
            at_cpu_limit=at_cpu_limit,
            coverage=coverage,
            cpu_limit_mhz=cpu_limit_mhz,
            cpu_limit_ratio=cpu_limit_ratio,
            cpu_ratio=cpu_ratio,
            disk_allocated_bytes=disk_allocated_bytes,
            disk_capacity_bytes=disk_capacity_bytes,
            disk_io_bytes_per_second=disk_io_bytes_per_second,
            idle=idle,
            insufficient_data=insufficient_data,
            memory_mb=memory_mb,
            memory_used_bytes=memory_used_bytes,
            name=name,
            network_bytes_per_second=network_bytes_per_second,
            node_id=node_id,
            oversized_cpu=oversized_cpu,
            oversized_memory=oversized_memory,
            status=status,
            vcpus=vcpus,
            vm_id=vm_id,
        )

        vm_usage.additional_properties = d
        return vm_usage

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
