from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.network_cluster_usage import NetworkClusterUsage
    from ..models.network_router_rule import NetworkRouterRule


T = TypeVar("T", bound="NetworkUsage")


@_attrs_define
class NetworkUsage:
    """
    Attributes:
        clusters (list[NetworkClusterUsage] | Unset): What keeps the network in each cluster of its set the caller
            reads, the primary first.
        router (NetworkRouterRule | Unset): The router the network is attached to and what it allows of the network's
            set. Omitted when it is attached to none.
    """

    clusters: list[NetworkClusterUsage] | Unset = UNSET
    router: NetworkRouterRule | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        clusters: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.clusters, Unset):
            clusters = []
            for clusters_item_data in self.clusters:
                clusters_item = clusters_item_data.to_dict()
                clusters.append(clusters_item)

        router: dict[str, Any] | Unset = UNSET
        if not isinstance(self.router, Unset):
            router = self.router.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if clusters is not UNSET:
            field_dict["clusters"] = clusters
        if router is not UNSET:
            field_dict["router"] = router

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.network_cluster_usage import NetworkClusterUsage
        from ..models.network_router_rule import NetworkRouterRule

        d = dict(src_dict)
        _clusters = d.pop("clusters", UNSET)
        clusters: list[NetworkClusterUsage] | Unset = UNSET
        if _clusters is not UNSET:
            clusters = []
            for clusters_item_data in _clusters:
                clusters_item = NetworkClusterUsage.from_dict(clusters_item_data)

                clusters.append(clusters_item)

        _router = d.pop("router", UNSET)
        router: NetworkRouterRule | Unset
        if isinstance(_router, Unset):
            router = UNSET
        else:
            router = NetworkRouterRule.from_dict(_router)

        network_usage = cls(
            clusters=clusters,
            router=router,
        )

        network_usage.additional_properties = d
        return network_usage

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
