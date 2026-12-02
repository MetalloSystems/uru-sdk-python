from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.router_gateway import RouterGateway
    from ..models.router_network import RouterNetwork


T = TypeVar("T", bound="RouterInfo")


@_attrs_define
class RouterInfo:
    """
    Attributes:
        cluster_id (str | Unset): Deprecated, read cluster_ids instead. One cluster of cluster_ids: the router's primary
            cluster when the caller can read it, else the first of cluster_ids.
        cluster_ids (list[str] | Unset): The clusters the router is available in that the caller can read. It routes
            networks of these clusters, and has its gateway in each.
        folder_id (str | Unset): The Network folder the router is filed in; omitted when it is in none.
        gateway (RouterGateway | Unset): The router's external gateway; omitted when it has none.
        name (str | Unset): The router's display name.
        networks (list[RouterNetwork] | Unset): The networks attached to the router that the caller reads, each with the
            address the router holds on it, which is that network's gateway.
        other_cluster_count (int | Unset): Deprecated. Deprecated, read other_clusters instead. 1 when the router is
            available in clusters the caller cannot read too, else 0, never a count of them.
        other_clusters (bool | Unset): True when the router is available in clusters the caller cannot read too, never
            named or counted.
        other_networks (bool | Unset): True when networks the caller may not read are attached too. They are never
            counted or named.
        uuid (str | Unset): The router's id.
    """

    cluster_id: str | Unset = UNSET
    cluster_ids: list[str] | Unset = UNSET
    folder_id: str | Unset = UNSET
    gateway: RouterGateway | Unset = UNSET
    name: str | Unset = UNSET
    networks: list[RouterNetwork] | Unset = UNSET
    other_cluster_count: int | Unset = UNSET
    other_clusters: bool | Unset = UNSET
    other_networks: bool | Unset = UNSET
    uuid: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        cluster_id = self.cluster_id

        cluster_ids: list[str] | Unset = UNSET
        if not isinstance(self.cluster_ids, Unset):
            cluster_ids = self.cluster_ids

        folder_id = self.folder_id

        gateway: dict[str, Any] | Unset = UNSET
        if not isinstance(self.gateway, Unset):
            gateway = self.gateway.to_dict()

        name = self.name

        networks: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.networks, Unset):
            networks = []
            for networks_item_data in self.networks:
                networks_item = networks_item_data.to_dict()
                networks.append(networks_item)

        other_cluster_count = self.other_cluster_count

        other_clusters = self.other_clusters

        other_networks = self.other_networks

        uuid = self.uuid

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if cluster_id is not UNSET:
            field_dict["cluster_id"] = cluster_id
        if cluster_ids is not UNSET:
            field_dict["cluster_ids"] = cluster_ids
        if folder_id is not UNSET:
            field_dict["folder_id"] = folder_id
        if gateway is not UNSET:
            field_dict["gateway"] = gateway
        if name is not UNSET:
            field_dict["name"] = name
        if networks is not UNSET:
            field_dict["networks"] = networks
        if other_cluster_count is not UNSET:
            field_dict["other_cluster_count"] = other_cluster_count
        if other_clusters is not UNSET:
            field_dict["other_clusters"] = other_clusters
        if other_networks is not UNSET:
            field_dict["other_networks"] = other_networks
        if uuid is not UNSET:
            field_dict["uuid"] = uuid

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.router_gateway import RouterGateway
        from ..models.router_network import RouterNetwork

        d = dict(src_dict)
        cluster_id = d.pop("cluster_id", UNSET)

        cluster_ids = cast(list[str], d.pop("cluster_ids", UNSET))

        folder_id = d.pop("folder_id", UNSET)

        _gateway = d.pop("gateway", UNSET)
        gateway: RouterGateway | Unset
        if isinstance(_gateway, Unset):
            gateway = UNSET
        else:
            gateway = RouterGateway.from_dict(_gateway)

        name = d.pop("name", UNSET)

        _networks = d.pop("networks", UNSET)
        networks: list[RouterNetwork] | Unset = UNSET
        if _networks is not UNSET:
            networks = []
            for networks_item_data in _networks:
                networks_item = RouterNetwork.from_dict(networks_item_data)

                networks.append(networks_item)

        other_cluster_count = d.pop("other_cluster_count", UNSET)

        other_clusters = d.pop("other_clusters", UNSET)

        other_networks = d.pop("other_networks", UNSET)

        uuid = d.pop("uuid", UNSET)

        router_info = cls(
            cluster_id=cluster_id,
            cluster_ids=cluster_ids,
            folder_id=folder_id,
            gateway=gateway,
            name=name,
            networks=networks,
            other_cluster_count=other_cluster_count,
            other_clusters=other_clusters,
            other_networks=other_networks,
            uuid=uuid,
        )

        router_info.additional_properties = d
        return router_info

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
