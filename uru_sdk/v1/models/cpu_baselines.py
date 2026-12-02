from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.cpu_baseline import CPUBaseline


T = TypeVar("T", bound="CPUBaselines")


@_attrs_define
class CPUBaselines:
    """
    Attributes:
        baselines (list[CPUBaseline] | Unset): Every baseline Uru offers, by vendor, oldest generation first.
        current (str | Unset): The cluster's CPU baseline: host, or one of baselines' models. Example: host.
        newest (str | Unset): The model of the newest baseline every node of the cluster can run, empty when there is
            none: no node has reported its CPU models, or the nodes share no CPU generation, as AMD and Intel nodes do not.
            Example: EPYC-Rome.
        nodes (int | Unset): How many of the cluster's nodes each baseline was checked against: every online node, and
            every offline one that reported its CPU models. A baseline with fewer than this many nodes unable runs on at
            least one.
        other_nodes (bool | Unset): True when the cluster has nodes the caller may not read: nodes and each baseline's
            unable then count and name only the nodes it reads.
        vms_awaiting_restart (int | Unset): How many of the cluster's running (or suspended) vms booted with another CPU
            than current: each takes current only when it next starts from off.
    """

    baselines: list[CPUBaseline] | Unset = UNSET
    current: str | Unset = UNSET
    newest: str | Unset = UNSET
    nodes: int | Unset = UNSET
    other_nodes: bool | Unset = UNSET
    vms_awaiting_restart: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        baselines: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.baselines, Unset):
            baselines = []
            for baselines_item_data in self.baselines:
                baselines_item = baselines_item_data.to_dict()
                baselines.append(baselines_item)

        current = self.current

        newest = self.newest

        nodes = self.nodes

        other_nodes = self.other_nodes

        vms_awaiting_restart = self.vms_awaiting_restart

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if baselines is not UNSET:
            field_dict["baselines"] = baselines
        if current is not UNSET:
            field_dict["current"] = current
        if newest is not UNSET:
            field_dict["newest"] = newest
        if nodes is not UNSET:
            field_dict["nodes"] = nodes
        if other_nodes is not UNSET:
            field_dict["other_nodes"] = other_nodes
        if vms_awaiting_restart is not UNSET:
            field_dict["vms_awaiting_restart"] = vms_awaiting_restart

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.cpu_baseline import CPUBaseline

        d = dict(src_dict)
        _baselines = d.pop("baselines", UNSET)
        baselines: list[CPUBaseline] | Unset = UNSET
        if _baselines is not UNSET:
            baselines = []
            for baselines_item_data in _baselines:
                baselines_item = CPUBaseline.from_dict(baselines_item_data)

                baselines.append(baselines_item)

        current = d.pop("current", UNSET)

        newest = d.pop("newest", UNSET)

        nodes = d.pop("nodes", UNSET)

        other_nodes = d.pop("other_nodes", UNSET)

        vms_awaiting_restart = d.pop("vms_awaiting_restart", UNSET)

        cpu_baselines = cls(
            baselines=baselines,
            current=current,
            newest=newest,
            nodes=nodes,
            other_nodes=other_nodes,
            vms_awaiting_restart=vms_awaiting_restart,
        )

        cpu_baselines.additional_properties = d
        return cpu_baselines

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
