from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.node_counts import NodeCounts
    from ..models.summary_problem import SummaryProblem
    from ..models.task_counts import TaskCounts
    from ..models.vm_counts import VMCounts


T = TypeVar("T", bound="ClusterSummary")


@_attrs_define
class ClusterSummary:
    """
    Attributes:
        cluster_id (str | Unset): The cluster's UUID.
        cpu_pct (float | Unset): The average CPU use of the nodes that are online, in percent (0 to 100). 0 when none
            is.
        cpu_threads (int | Unset): The logical CPUs of the nodes that are online.
        nodes (NodeCounts | Unset): The nodes, by state.
        problems (list[SummaryProblem] | Unset): The first few things that need someone, worst first: offline nodes,
            nodes whose update was reverted, VMs in error or not responding, then failed tasks. At most 8: the counts say
            how many there are in all.
        ram_total (int | Unset): The physical memory of the nodes that are online, in bytes.
        ram_used (int | Unset): The memory in use on the nodes that are online, in bytes.
        tasks (TaskCounts | Unset): The tasks of the window, by outcome.
        vms (VMCounts | Unset): The VMs, by state, as GET /vms lists them.
    """

    cluster_id: str | Unset = UNSET
    cpu_pct: float | Unset = UNSET
    cpu_threads: int | Unset = UNSET
    nodes: NodeCounts | Unset = UNSET
    problems: list[SummaryProblem] | Unset = UNSET
    ram_total: int | Unset = UNSET
    ram_used: int | Unset = UNSET
    tasks: TaskCounts | Unset = UNSET
    vms: VMCounts | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        cluster_id = self.cluster_id

        cpu_pct = self.cpu_pct

        cpu_threads = self.cpu_threads

        nodes: dict[str, Any] | Unset = UNSET
        if not isinstance(self.nodes, Unset):
            nodes = self.nodes.to_dict()

        problems: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.problems, Unset):
            problems = []
            for problems_item_data in self.problems:
                problems_item = problems_item_data.to_dict()
                problems.append(problems_item)

        ram_total = self.ram_total

        ram_used = self.ram_used

        tasks: dict[str, Any] | Unset = UNSET
        if not isinstance(self.tasks, Unset):
            tasks = self.tasks.to_dict()

        vms: dict[str, Any] | Unset = UNSET
        if not isinstance(self.vms, Unset):
            vms = self.vms.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if cluster_id is not UNSET:
            field_dict["cluster_id"] = cluster_id
        if cpu_pct is not UNSET:
            field_dict["cpu_pct"] = cpu_pct
        if cpu_threads is not UNSET:
            field_dict["cpu_threads"] = cpu_threads
        if nodes is not UNSET:
            field_dict["nodes"] = nodes
        if problems is not UNSET:
            field_dict["problems"] = problems
        if ram_total is not UNSET:
            field_dict["ram_total"] = ram_total
        if ram_used is not UNSET:
            field_dict["ram_used"] = ram_used
        if tasks is not UNSET:
            field_dict["tasks"] = tasks
        if vms is not UNSET:
            field_dict["vms"] = vms

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.node_counts import NodeCounts
        from ..models.summary_problem import SummaryProblem
        from ..models.task_counts import TaskCounts
        from ..models.vm_counts import VMCounts

        d = dict(src_dict)
        cluster_id = d.pop("cluster_id", UNSET)

        cpu_pct = d.pop("cpu_pct", UNSET)

        cpu_threads = d.pop("cpu_threads", UNSET)

        _nodes = d.pop("nodes", UNSET)
        nodes: NodeCounts | Unset
        if isinstance(_nodes, Unset):
            nodes = UNSET
        else:
            nodes = NodeCounts.from_dict(_nodes)

        _problems = d.pop("problems", UNSET)
        problems: list[SummaryProblem] | Unset = UNSET
        if _problems is not UNSET:
            problems = []
            for problems_item_data in _problems:
                problems_item = SummaryProblem.from_dict(problems_item_data)

                problems.append(problems_item)

        ram_total = d.pop("ram_total", UNSET)

        ram_used = d.pop("ram_used", UNSET)

        _tasks = d.pop("tasks", UNSET)
        tasks: TaskCounts | Unset
        if isinstance(_tasks, Unset):
            tasks = UNSET
        else:
            tasks = TaskCounts.from_dict(_tasks)

        _vms = d.pop("vms", UNSET)
        vms: VMCounts | Unset
        if isinstance(_vms, Unset):
            vms = UNSET
        else:
            vms = VMCounts.from_dict(_vms)

        cluster_summary = cls(
            cluster_id=cluster_id,
            cpu_pct=cpu_pct,
            cpu_threads=cpu_threads,
            nodes=nodes,
            problems=problems,
            ram_total=ram_total,
            ram_used=ram_used,
            tasks=tasks,
            vms=vms,
        )

        cluster_summary.additional_properties = d
        return cluster_summary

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
