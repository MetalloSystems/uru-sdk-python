from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="ClusterGateway")


@_attrs_define
class ClusterGateway:
    """
    Attributes:
        cluster_id (str | Unset): The cluster.
        ip_address (str | Unset): The gateway's address on the external network. In a request, empty allocates a free
            one picked at random.
        node_ids (list[str] | Unset): The gateway nodes there, highest priority first: the first is the preferred active
            node, the rest standbys. They are the external network's uplink nodes in the cluster, or every node of the
            cluster for a network on the built-in Management uplink. Omitted in a request.
        other_nodes (bool | Unset): True when node_ids leaves out gateway nodes the caller may not read. Omitted in a
            request.
    """

    cluster_id: str | Unset = UNSET
    ip_address: str | Unset = UNSET
    node_ids: list[str] | Unset = UNSET
    other_nodes: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        cluster_id = self.cluster_id

        ip_address = self.ip_address

        node_ids: list[str] | Unset = UNSET
        if not isinstance(self.node_ids, Unset):
            node_ids = self.node_ids

        other_nodes = self.other_nodes

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if cluster_id is not UNSET:
            field_dict["cluster_id"] = cluster_id
        if ip_address is not UNSET:
            field_dict["ip_address"] = ip_address
        if node_ids is not UNSET:
            field_dict["node_ids"] = node_ids
        if other_nodes is not UNSET:
            field_dict["other_nodes"] = other_nodes

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        cluster_id = d.pop("cluster_id", UNSET)

        ip_address = d.pop("ip_address", UNSET)

        node_ids = cast(list[str], d.pop("node_ids", UNSET))

        other_nodes = d.pop("other_nodes", UNSET)

        cluster_gateway = cls(
            cluster_id=cluster_id,
            ip_address=ip_address,
            node_ids=node_ids,
            other_nodes=other_nodes,
        )

        cluster_gateway.additional_properties = d
        return cluster_gateway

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
