from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.cluster_summary import ClusterSummary
    from ..models.fleet_summary_node_vms import FleetSummaryNodeVms
    from ..models.summary import Summary


T = TypeVar("T", bound="FleetSummary")


@_attrs_define
class FleetSummary:
    """
    Attributes:
        clusters (list[ClusterSummary] | Unset): One entry for each cluster the caller reads, in the order GET /clusters
            lists them.
        fleet (Summary | Unset): Everything the caller reads together, including what is in no cluster the caller reads,
            and tasks in no cluster at all.
        node_vms (FleetSummaryNodeVms | Unset): How many of the VMs the caller reads are on each node, by node id. A
            node with none is left out.
    """

    clusters: list[ClusterSummary] | Unset = UNSET
    fleet: Summary | Unset = UNSET
    node_vms: FleetSummaryNodeVms | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        clusters: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.clusters, Unset):
            clusters = []
            for clusters_item_data in self.clusters:
                clusters_item = clusters_item_data.to_dict()
                clusters.append(clusters_item)

        fleet: dict[str, Any] | Unset = UNSET
        if not isinstance(self.fleet, Unset):
            fleet = self.fleet.to_dict()

        node_vms: dict[str, Any] | Unset = UNSET
        if not isinstance(self.node_vms, Unset):
            node_vms = self.node_vms.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if clusters is not UNSET:
            field_dict["clusters"] = clusters
        if fleet is not UNSET:
            field_dict["fleet"] = fleet
        if node_vms is not UNSET:
            field_dict["node_vms"] = node_vms

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.cluster_summary import ClusterSummary
        from ..models.fleet_summary_node_vms import FleetSummaryNodeVms
        from ..models.summary import Summary

        d = dict(src_dict)
        _clusters = d.pop("clusters", UNSET)
        clusters: list[ClusterSummary] | Unset = UNSET
        if _clusters is not UNSET:
            clusters = []
            for clusters_item_data in _clusters:
                clusters_item = ClusterSummary.from_dict(clusters_item_data)

                clusters.append(clusters_item)

        _fleet = d.pop("fleet", UNSET)
        fleet: Summary | Unset
        if isinstance(_fleet, Unset):
            fleet = UNSET
        else:
            fleet = Summary.from_dict(_fleet)

        _node_vms = d.pop("node_vms", UNSET)
        node_vms: FleetSummaryNodeVms | Unset
        if isinstance(_node_vms, Unset):
            node_vms = UNSET
        else:
            node_vms = FleetSummaryNodeVms.from_dict(_node_vms)

        fleet_summary = cls(
            clusters=clusters,
            fleet=fleet,
            node_vms=node_vms,
        )

        fleet_summary.additional_properties = d
        return fleet_summary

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
