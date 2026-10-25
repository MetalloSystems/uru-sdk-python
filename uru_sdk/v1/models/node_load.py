from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="NodeLoad")


@_attrs_define
class NodeLoad:
    """
    Attributes:
        capacity_mb (int | Unset): The node's memory available to vms, in MiB.
        committed_mb (int | Unset): The memory of the vms placed on the node, in MiB.
        cpu_ratio (float | Unset): The share of the node's CPU in use, 0 to 1.
        hostname (str | Unset): The node's host name.
        load (float | Unset): The larger of memory_ratio and cpu_ratio. It is what the balancer evens out.
        memory_ratio (float | Unset): Committed_mb divided by capacity_mb. Above 1 means the node is overcommitted.
        node_id (str | Unset): The UUID of the node.
    """

    capacity_mb: int | Unset = UNSET
    committed_mb: int | Unset = UNSET
    cpu_ratio: float | Unset = UNSET
    hostname: str | Unset = UNSET
    load: float | Unset = UNSET
    memory_ratio: float | Unset = UNSET
    node_id: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        capacity_mb = self.capacity_mb

        committed_mb = self.committed_mb

        cpu_ratio = self.cpu_ratio

        hostname = self.hostname

        load = self.load

        memory_ratio = self.memory_ratio

        node_id = self.node_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if capacity_mb is not UNSET:
            field_dict["capacity_mb"] = capacity_mb
        if committed_mb is not UNSET:
            field_dict["committed_mb"] = committed_mb
        if cpu_ratio is not UNSET:
            field_dict["cpu_ratio"] = cpu_ratio
        if hostname is not UNSET:
            field_dict["hostname"] = hostname
        if load is not UNSET:
            field_dict["load"] = load
        if memory_ratio is not UNSET:
            field_dict["memory_ratio"] = memory_ratio
        if node_id is not UNSET:
            field_dict["node_id"] = node_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        capacity_mb = d.pop("capacity_mb", UNSET)

        committed_mb = d.pop("committed_mb", UNSET)

        cpu_ratio = d.pop("cpu_ratio", UNSET)

        hostname = d.pop("hostname", UNSET)

        load = d.pop("load", UNSET)

        memory_ratio = d.pop("memory_ratio", UNSET)

        node_id = d.pop("node_id", UNSET)

        node_load = cls(
            capacity_mb=capacity_mb,
            committed_mb=committed_mb,
            cpu_ratio=cpu_ratio,
            hostname=hostname,
            load=load,
            memory_ratio=memory_ratio,
            node_id=node_id,
        )

        node_load.additional_properties = d
        return node_load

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
