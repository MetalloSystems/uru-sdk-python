from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.failover_capacity import FailoverCapacity
    from ..models.node_ha_status import NodeHAStatus
    from ..models.vm_failover import VMFailover


T = TypeVar("T", bound="HAStatus")


@_attrs_define
class HAStatus:
    """
    Attributes:
        capacity (FailoverCapacity | Unset): The cluster's memory under the failover policy, in MiB.
        enabled (bool | Unset): Whether HA is turned on for the cluster.
        failovers (list[VMFailover] | Unset): The vms of failed nodes that are still being worked through or waiting for
            their node to return, those the caller reads.
        licensed (bool | Unset): Whether the license allows enabling and changing HA.
        nodes (list[NodeHAStatus] | Unset): The HA state of each node of the cluster the caller reads.
        other_nodes (bool | Unset): True when the cluster has nodes the caller may not read, left out of nodes.
            capacity.hosts is then 0.
    """

    capacity: FailoverCapacity | Unset = UNSET
    enabled: bool | Unset = UNSET
    failovers: list[VMFailover] | Unset = UNSET
    licensed: bool | Unset = UNSET
    nodes: list[NodeHAStatus] | Unset = UNSET
    other_nodes: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        capacity: dict[str, Any] | Unset = UNSET
        if not isinstance(self.capacity, Unset):
            capacity = self.capacity.to_dict()

        enabled = self.enabled

        failovers: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.failovers, Unset):
            failovers = []
            for failovers_item_data in self.failovers:
                failovers_item = failovers_item_data.to_dict()
                failovers.append(failovers_item)

        licensed = self.licensed

        nodes: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.nodes, Unset):
            nodes = []
            for nodes_item_data in self.nodes:
                nodes_item = nodes_item_data.to_dict()
                nodes.append(nodes_item)

        other_nodes = self.other_nodes

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if capacity is not UNSET:
            field_dict["capacity"] = capacity
        if enabled is not UNSET:
            field_dict["enabled"] = enabled
        if failovers is not UNSET:
            field_dict["failovers"] = failovers
        if licensed is not UNSET:
            field_dict["licensed"] = licensed
        if nodes is not UNSET:
            field_dict["nodes"] = nodes
        if other_nodes is not UNSET:
            field_dict["other_nodes"] = other_nodes

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.failover_capacity import FailoverCapacity
        from ..models.node_ha_status import NodeHAStatus
        from ..models.vm_failover import VMFailover

        d = dict(src_dict)
        _capacity = d.pop("capacity", UNSET)
        capacity: FailoverCapacity | Unset
        if isinstance(_capacity, Unset):
            capacity = UNSET
        else:
            capacity = FailoverCapacity.from_dict(_capacity)

        enabled = d.pop("enabled", UNSET)

        _failovers = d.pop("failovers", UNSET)
        failovers: list[VMFailover] | Unset = UNSET
        if _failovers is not UNSET:
            failovers = []
            for failovers_item_data in _failovers:
                failovers_item = VMFailover.from_dict(failovers_item_data)

                failovers.append(failovers_item)

        licensed = d.pop("licensed", UNSET)

        _nodes = d.pop("nodes", UNSET)
        nodes: list[NodeHAStatus] | Unset = UNSET
        if _nodes is not UNSET:
            nodes = []
            for nodes_item_data in _nodes:
                nodes_item = NodeHAStatus.from_dict(nodes_item_data)

                nodes.append(nodes_item)

        other_nodes = d.pop("other_nodes", UNSET)

        ha_status = cls(
            capacity=capacity,
            enabled=enabled,
            failovers=failovers,
            licensed=licensed,
            nodes=nodes,
            other_nodes=other_nodes,
        )

        ha_status.additional_properties = d
        return ha_status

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
