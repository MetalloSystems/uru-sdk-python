from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.cluster_gateway import ClusterGateway


T = TypeVar("T", bound="RouterGateway")


@_attrs_define
class RouterGateway:
    """The router's external gateway; omitted when it has none.

    Attributes:
        cluster_gateways (list[ClusterGateway] | Unset): The gateway in each cluster of cluster_ids, the router's
            primary first.
        ip_address (str | Unset): Deprecated, read cluster_gateways instead. The address of the gateway in the cluster
            cluster_id shows.
        network_id (str | Unset): The UUID of the external network the gateway sits on. Empty when the caller may not
            read that network.
        network_name (str | Unset): The name of the network in network_id, for display. Omitted when the caller may not
            read that network.
        node_ids (list[str] | Unset): Deprecated, read cluster_gateways instead. The gateway nodes in the cluster
            cluster_id shows.
        other_nodes (bool | Unset): Deprecated, read cluster_gateways instead. True when node_ids leaves out gateway
            nodes the caller may not read.
        snat_enabled (bool | Unset): True when the router rewrites the addresses of vms on its attached overlay networks
            to ip_address when they leave.
    """

    cluster_gateways: list[ClusterGateway] | Unset = UNSET
    ip_address: str | Unset = UNSET
    network_id: str | Unset = UNSET
    network_name: str | Unset = UNSET
    node_ids: list[str] | Unset = UNSET
    other_nodes: bool | Unset = UNSET
    snat_enabled: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        cluster_gateways: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.cluster_gateways, Unset):
            cluster_gateways = []
            for cluster_gateways_item_data in self.cluster_gateways:
                cluster_gateways_item = cluster_gateways_item_data.to_dict()
                cluster_gateways.append(cluster_gateways_item)

        ip_address = self.ip_address

        network_id = self.network_id

        network_name = self.network_name

        node_ids: list[str] | Unset = UNSET
        if not isinstance(self.node_ids, Unset):
            node_ids = self.node_ids

        other_nodes = self.other_nodes

        snat_enabled = self.snat_enabled

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if cluster_gateways is not UNSET:
            field_dict["cluster_gateways"] = cluster_gateways
        if ip_address is not UNSET:
            field_dict["ip_address"] = ip_address
        if network_id is not UNSET:
            field_dict["network_id"] = network_id
        if network_name is not UNSET:
            field_dict["network_name"] = network_name
        if node_ids is not UNSET:
            field_dict["node_ids"] = node_ids
        if other_nodes is not UNSET:
            field_dict["other_nodes"] = other_nodes
        if snat_enabled is not UNSET:
            field_dict["snat_enabled"] = snat_enabled

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.cluster_gateway import ClusterGateway

        d = dict(src_dict)
        _cluster_gateways = d.pop("cluster_gateways", UNSET)
        cluster_gateways: list[ClusterGateway] | Unset = UNSET
        if _cluster_gateways is not UNSET:
            cluster_gateways = []
            for cluster_gateways_item_data in _cluster_gateways:
                cluster_gateways_item = ClusterGateway.from_dict(cluster_gateways_item_data)

                cluster_gateways.append(cluster_gateways_item)

        ip_address = d.pop("ip_address", UNSET)

        network_id = d.pop("network_id", UNSET)

        network_name = d.pop("network_name", UNSET)

        node_ids = cast(list[str], d.pop("node_ids", UNSET))

        other_nodes = d.pop("other_nodes", UNSET)

        snat_enabled = d.pop("snat_enabled", UNSET)

        router_gateway = cls(
            cluster_gateways=cluster_gateways,
            ip_address=ip_address,
            network_id=network_id,
            network_name=network_name,
            node_ids=node_ids,
            other_nodes=other_nodes,
            snat_enabled=snat_enabled,
        )

        router_gateway.additional_properties = d
        return router_gateway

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
