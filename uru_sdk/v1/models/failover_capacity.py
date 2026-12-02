from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="FailoverCapacity")


@_attrs_define
class FailoverCapacity:
    """The cluster's memory under the failover policy, in MiB.

    Attributes:
        committed_mb (int | Unset): The memory of the cluster's vms counted as committed, in MiB.
        host_failures_tolerated (int | Unset): The configured number of node failures to keep memory free for.
        hosts (int | Unset): How many nodes with known memory capacity the cluster has. 0 for a caller who may not read
            every node of the cluster.
        reserved_mb (int | Unset): The memory kept free for failover, in MiB: the capacity of the
            host_failures_tolerated largest nodes.
        tolerable_failures (int | Unset): How many node failures the committed memory could survive right now.
        total_mb (int | Unset): The memory capacity of all those nodes together, in MiB.
        usable_mb (int | Unset): Total_mb minus reserved_mb, in MiB: what vms may commit under the policy.
    """

    committed_mb: int | Unset = UNSET
    host_failures_tolerated: int | Unset = UNSET
    hosts: int | Unset = UNSET
    reserved_mb: int | Unset = UNSET
    tolerable_failures: int | Unset = UNSET
    total_mb: int | Unset = UNSET
    usable_mb: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        committed_mb = self.committed_mb

        host_failures_tolerated = self.host_failures_tolerated

        hosts = self.hosts

        reserved_mb = self.reserved_mb

        tolerable_failures = self.tolerable_failures

        total_mb = self.total_mb

        usable_mb = self.usable_mb

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if committed_mb is not UNSET:
            field_dict["committed_mb"] = committed_mb
        if host_failures_tolerated is not UNSET:
            field_dict["host_failures_tolerated"] = host_failures_tolerated
        if hosts is not UNSET:
            field_dict["hosts"] = hosts
        if reserved_mb is not UNSET:
            field_dict["reserved_mb"] = reserved_mb
        if tolerable_failures is not UNSET:
            field_dict["tolerable_failures"] = tolerable_failures
        if total_mb is not UNSET:
            field_dict["total_mb"] = total_mb
        if usable_mb is not UNSET:
            field_dict["usable_mb"] = usable_mb

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        committed_mb = d.pop("committed_mb", UNSET)

        host_failures_tolerated = d.pop("host_failures_tolerated", UNSET)

        hosts = d.pop("hosts", UNSET)

        reserved_mb = d.pop("reserved_mb", UNSET)

        tolerable_failures = d.pop("tolerable_failures", UNSET)

        total_mb = d.pop("total_mb", UNSET)

        usable_mb = d.pop("usable_mb", UNSET)

        failover_capacity = cls(
            committed_mb=committed_mb,
            host_failures_tolerated=host_failures_tolerated,
            hosts=hosts,
            reserved_mb=reserved_mb,
            tolerable_failures=tolerable_failures,
            total_mb=total_mb,
            usable_mb=usable_mb,
        )

        failover_capacity.additional_properties = d
        return failover_capacity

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
