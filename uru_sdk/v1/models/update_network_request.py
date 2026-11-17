from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.cluster_uplink_request import ClusterUplinkRequest


T = TypeVar("T", bound="UpdateNetworkRequest")


@_attrs_define
class UpdateNetworkRequest:
    """
    Attributes:
        cluster_ids (list[str] | Unset): Replaces the clusters the network is available in, one or more. A cluster taken
            out must have no vm with a NIC on the network, router attached to it or reserved IP on it (409, naming them).
            Every cluster added or taken out needs cluster.attach.
        cluster_uplinks (list[ClusterUplinkRequest] | Unset): For a VLAN network, the uplink it rides in each cluster
            cluster_ids adds, as on create. A cluster it is in already keeps its uplink: changing it is a 422. A network on
            the Management uplink rides it in a cluster added without one.
        dhcp_guard (bool | Unset): Turns the DHCP guard on or off; overlay networks only.
        dns_servers (list[str] | Unset): Replaces the IPv4 addresses handed out through DHCP. An empty list clears them.
        enable_dhcp (bool | Unset): Turns DHCP on or off for the network.
        external (bool | Unset): Marks a VLAN network with a cidr and a gateway as a router gateway and reserved IP
            pool. It can be turned off only while no router gateway or reserved IP uses the network.
        gateway (str | Unset): The new gateway IPv4 address, inside the subnet. An empty string clears it, which an
            external network refuses (422). Refused while a router is attached, since its interface holds that address.
        ip_range_end (str | Unset): The last address vms may be given. Set it together with ip_range_start. Both empty
            means the whole subnet.
        ip_range_start (str | Unset): The first address vms may be given. Set it together with ip_range_end. Both empty
            means the whole subnet. Addresses already outside a new range keep working.
        mtu (int | Unset): The network's MTU in bytes, 1280 to 9000.
        name (str | Unset): The network's new display name.
        vlan_id (int | Unset): Retags a VLAN network; 0 makes it untagged.
    """

    cluster_ids: list[str] | Unset = UNSET
    cluster_uplinks: list[ClusterUplinkRequest] | Unset = UNSET
    dhcp_guard: bool | Unset = UNSET
    dns_servers: list[str] | Unset = UNSET
    enable_dhcp: bool | Unset = UNSET
    external: bool | Unset = UNSET
    gateway: str | Unset = UNSET
    ip_range_end: str | Unset = UNSET
    ip_range_start: str | Unset = UNSET
    mtu: int | Unset = UNSET
    name: str | Unset = UNSET
    vlan_id: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        cluster_ids: list[str] | Unset = UNSET
        if not isinstance(self.cluster_ids, Unset):
            cluster_ids = self.cluster_ids

        cluster_uplinks: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.cluster_uplinks, Unset):
            cluster_uplinks = []
            for cluster_uplinks_item_data in self.cluster_uplinks:
                cluster_uplinks_item = cluster_uplinks_item_data.to_dict()
                cluster_uplinks.append(cluster_uplinks_item)

        dhcp_guard = self.dhcp_guard

        dns_servers: list[str] | Unset = UNSET
        if not isinstance(self.dns_servers, Unset):
            dns_servers = self.dns_servers

        enable_dhcp = self.enable_dhcp

        external = self.external

        gateway = self.gateway

        ip_range_end = self.ip_range_end

        ip_range_start = self.ip_range_start

        mtu = self.mtu

        name = self.name

        vlan_id = self.vlan_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if cluster_ids is not UNSET:
            field_dict["cluster_ids"] = cluster_ids
        if cluster_uplinks is not UNSET:
            field_dict["cluster_uplinks"] = cluster_uplinks
        if dhcp_guard is not UNSET:
            field_dict["dhcp_guard"] = dhcp_guard
        if dns_servers is not UNSET:
            field_dict["dns_servers"] = dns_servers
        if enable_dhcp is not UNSET:
            field_dict["enable_dhcp"] = enable_dhcp
        if external is not UNSET:
            field_dict["external"] = external
        if gateway is not UNSET:
            field_dict["gateway"] = gateway
        if ip_range_end is not UNSET:
            field_dict["ip_range_end"] = ip_range_end
        if ip_range_start is not UNSET:
            field_dict["ip_range_start"] = ip_range_start
        if mtu is not UNSET:
            field_dict["mtu"] = mtu
        if name is not UNSET:
            field_dict["name"] = name
        if vlan_id is not UNSET:
            field_dict["vlan_id"] = vlan_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.cluster_uplink_request import ClusterUplinkRequest

        d = dict(src_dict)
        cluster_ids = cast(list[str], d.pop("cluster_ids", UNSET))

        _cluster_uplinks = d.pop("cluster_uplinks", UNSET)
        cluster_uplinks: list[ClusterUplinkRequest] | Unset = UNSET
        if _cluster_uplinks is not UNSET:
            cluster_uplinks = []
            for cluster_uplinks_item_data in _cluster_uplinks:
                cluster_uplinks_item = ClusterUplinkRequest.from_dict(cluster_uplinks_item_data)

                cluster_uplinks.append(cluster_uplinks_item)

        dhcp_guard = d.pop("dhcp_guard", UNSET)

        dns_servers = cast(list[str], d.pop("dns_servers", UNSET))

        enable_dhcp = d.pop("enable_dhcp", UNSET)

        external = d.pop("external", UNSET)

        gateway = d.pop("gateway", UNSET)

        ip_range_end = d.pop("ip_range_end", UNSET)

        ip_range_start = d.pop("ip_range_start", UNSET)

        mtu = d.pop("mtu", UNSET)

        name = d.pop("name", UNSET)

        vlan_id = d.pop("vlan_id", UNSET)

        update_network_request = cls(
            cluster_ids=cluster_ids,
            cluster_uplinks=cluster_uplinks,
            dhcp_guard=dhcp_guard,
            dns_servers=dns_servers,
            enable_dhcp=enable_dhcp,
            external=external,
            gateway=gateway,
            ip_range_end=ip_range_end,
            ip_range_start=ip_range_start,
            mtu=mtu,
            name=name,
            vlan_id=vlan_id,
        )

        update_network_request.additional_properties = d
        return update_network_request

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
