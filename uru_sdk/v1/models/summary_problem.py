from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.summary_problem_kind import SummaryProblemKind
from ..types import UNSET, Unset

T = TypeVar("T", bound="SummaryProblem")


@_attrs_define
class SummaryProblem:
    """
    Attributes:
        cluster_id (None | str | Unset): The cluster it is in, a VM's its own even when the caller reads none of its
            node. Null for a task in no cluster.
        id (str | Unset): The id of the node, VM or task.
        kind (SummaryProblemKind | Unset): What is wrong: node_offline, node_reverted (its update did not take and it
            runs its previous build), vm_error, vm_not_responding, vm_inaccessible (no node reaches the storage of one of
            its disks) or task_failed.
        name (str | Unset): The node's hostname, the VM's name, or the name of what the task acted on.
        reason (str | Unset): node_reverted: why the update did not take, in the node's own words. task_failed: the
            task's message. Empty otherwise.
        task_type (str | Unset): task_failed: the operation, such as vm.start. Empty otherwise.
        vm_count (int | Unset): node_offline: how many of the VMs the caller reads are on the node. 0 otherwise.
    """

    cluster_id: None | str | Unset = UNSET
    id: str | Unset = UNSET
    kind: SummaryProblemKind | Unset = UNSET
    name: str | Unset = UNSET
    reason: str | Unset = UNSET
    task_type: str | Unset = UNSET
    vm_count: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        cluster_id: None | str | Unset
        if isinstance(self.cluster_id, Unset):
            cluster_id = UNSET
        else:
            cluster_id = self.cluster_id

        id = self.id

        kind: str | Unset = UNSET
        if not isinstance(self.kind, Unset):
            kind = self.kind.value

        name = self.name

        reason = self.reason

        task_type = self.task_type

        vm_count = self.vm_count

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if cluster_id is not UNSET:
            field_dict["cluster_id"] = cluster_id
        if id is not UNSET:
            field_dict["id"] = id
        if kind is not UNSET:
            field_dict["kind"] = kind
        if name is not UNSET:
            field_dict["name"] = name
        if reason is not UNSET:
            field_dict["reason"] = reason
        if task_type is not UNSET:
            field_dict["task_type"] = task_type
        if vm_count is not UNSET:
            field_dict["vm_count"] = vm_count

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_cluster_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        cluster_id = _parse_cluster_id(d.pop("cluster_id", UNSET))

        id = d.pop("id", UNSET)

        _kind = d.pop("kind", UNSET)
        kind: SummaryProblemKind | Unset
        if isinstance(_kind, Unset):
            kind = UNSET
        else:
            kind = SummaryProblemKind(_kind)

        name = d.pop("name", UNSET)

        reason = d.pop("reason", UNSET)

        task_type = d.pop("task_type", UNSET)

        vm_count = d.pop("vm_count", UNSET)

        summary_problem = cls(
            cluster_id=cluster_id,
            id=id,
            kind=kind,
            name=name,
            reason=reason,
            task_type=task_type,
            vm_count=vm_count,
        )

        summary_problem.additional_properties = d
        return summary_problem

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
