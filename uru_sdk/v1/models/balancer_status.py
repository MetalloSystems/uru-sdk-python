from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.balancer_status_automation_level import BalancerStatusAutomationLevel
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.balancer_recommendation import BalancerRecommendation
    from ..models.node_load import NodeLoad


T = TypeVar("T", bound="BalancerStatus")


@_attrs_define
class BalancerStatus:
    """
    Attributes:
        automation_level (BalancerStatusAutomationLevel | Unset): Manual (recommendations only), partially_automated
            (also places vms at power-on) or fully_automated (also applies its own recommendations).
        enabled (bool | Unset): Whether the balancer is turned on for the cluster.
        imbalance (float | Unset): How uneven the nodes' loads are now: the standard deviation of node load (a ratio, 0
            is perfectly even).
        licensed (bool | Unset): Whether the license allows enabling and changing the balancer.
        nodes (list[NodeLoad] | Unset): The load of each node the balancer considers that the caller reads.
        other_nodes (bool | Unset): True when the balancer considers nodes the caller may not read, left out of nodes.
        recommendations (list[BalancerRecommendation] | Unset): The balancer's proposed migrations and the recent ones
            already acted on, those whose VM and both nodes the caller reads.
        target (float | Unset): The imbalance the threshold aims for. 0 at threshold 1, which only relieves
            overcommitted nodes and never balances.
        threshold (int | Unset): The configured migration threshold, 1 (conservative) to 5 (aggressive).
    """

    automation_level: BalancerStatusAutomationLevel | Unset = UNSET
    enabled: bool | Unset = UNSET
    imbalance: float | Unset = UNSET
    licensed: bool | Unset = UNSET
    nodes: list[NodeLoad] | Unset = UNSET
    other_nodes: bool | Unset = UNSET
    recommendations: list[BalancerRecommendation] | Unset = UNSET
    target: float | Unset = UNSET
    threshold: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        automation_level: str | Unset = UNSET
        if not isinstance(self.automation_level, Unset):
            automation_level = self.automation_level.value

        enabled = self.enabled

        imbalance = self.imbalance

        licensed = self.licensed

        nodes: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.nodes, Unset):
            nodes = []
            for nodes_item_data in self.nodes:
                nodes_item = nodes_item_data.to_dict()
                nodes.append(nodes_item)

        other_nodes = self.other_nodes

        recommendations: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.recommendations, Unset):
            recommendations = []
            for recommendations_item_data in self.recommendations:
                recommendations_item = recommendations_item_data.to_dict()
                recommendations.append(recommendations_item)

        target = self.target

        threshold = self.threshold

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if automation_level is not UNSET:
            field_dict["automation_level"] = automation_level
        if enabled is not UNSET:
            field_dict["enabled"] = enabled
        if imbalance is not UNSET:
            field_dict["imbalance"] = imbalance
        if licensed is not UNSET:
            field_dict["licensed"] = licensed
        if nodes is not UNSET:
            field_dict["nodes"] = nodes
        if other_nodes is not UNSET:
            field_dict["other_nodes"] = other_nodes
        if recommendations is not UNSET:
            field_dict["recommendations"] = recommendations
        if target is not UNSET:
            field_dict["target"] = target
        if threshold is not UNSET:
            field_dict["threshold"] = threshold

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.balancer_recommendation import BalancerRecommendation
        from ..models.node_load import NodeLoad

        d = dict(src_dict)
        _automation_level = d.pop("automation_level", UNSET)
        automation_level: BalancerStatusAutomationLevel | Unset
        if isinstance(_automation_level, Unset):
            automation_level = UNSET
        else:
            automation_level = BalancerStatusAutomationLevel(_automation_level)

        enabled = d.pop("enabled", UNSET)

        imbalance = d.pop("imbalance", UNSET)

        licensed = d.pop("licensed", UNSET)

        _nodes = d.pop("nodes", UNSET)
        nodes: list[NodeLoad] | Unset = UNSET
        if _nodes is not UNSET:
            nodes = []
            for nodes_item_data in _nodes:
                nodes_item = NodeLoad.from_dict(nodes_item_data)

                nodes.append(nodes_item)

        other_nodes = d.pop("other_nodes", UNSET)

        _recommendations = d.pop("recommendations", UNSET)
        recommendations: list[BalancerRecommendation] | Unset = UNSET
        if _recommendations is not UNSET:
            recommendations = []
            for recommendations_item_data in _recommendations:
                recommendations_item = BalancerRecommendation.from_dict(recommendations_item_data)

                recommendations.append(recommendations_item)

        target = d.pop("target", UNSET)

        threshold = d.pop("threshold", UNSET)

        balancer_status = cls(
            automation_level=automation_level,
            enabled=enabled,
            imbalance=imbalance,
            licensed=licensed,
            nodes=nodes,
            other_nodes=other_nodes,
            recommendations=recommendations,
            target=target,
            threshold=threshold,
        )

        balancer_status.additional_properties = d
        return balancer_status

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
