from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.network_info_kind import NetworkInfoKind
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.cluster_uplink import ClusterUplink
    from ..models.network_outbound import NetworkOutbound


T = TypeVar("T", bound="NetworkInfo")


@_attrs_define
class NetworkInfo:
    """
    Attributes:
        bridge_name (str | Unset): Names the host bridge the segment rides, for display only (mgmt for the built-in
            Management network); empty otherwise.
        built_in (bool | Unset): True for the seeded Management network: it cannot be deleted.
        cidr (str | Unset): The network's IPv4 subnet, for example "10.0.0.0/24". Empty when the network has no managed
            subnet.
        cluster_id (str | Unset): Deprecated, read cluster_ids instead. One cluster of cluster_ids: the network's
            primary cluster when the caller can read it, else the first of cluster_ids.
        cluster_ids (list[str] | Unset): The clusters the network is available in that the caller can read. Its VMs run
            in any of them. Empty for the built-in Management network, which is in every cluster.
        cluster_uplinks (list[ClusterUplink] | Unset): For a "vlan" network, the uplink it rides in each cluster of
            cluster_ids.
        dhcp_enabled (bool | Unset): True when the network hands out addresses to its vms through DHCP.
        dhcp_guard (bool | Unset): On an overlay network, drops every DHCP server reply a VM on it sends, so only the
            network's own DHCP answers its vms.
        dns_servers (list[str] | Unset): Handed out through DHCP; empty means none.
        external (bool | Unset): Marks a managed "vlan" network that may serve as a router's external gateway and as a
            reserved IP pool.
        folder_id (str | Unset): The Network folder the network is filed in; omitted when it is in none. The built-in
            Management network is never filed.
        gateway (str | Unset): The default route vms on this network get through DHCP: the router interface's address
            while the network is attached to a router, the network's own gateway otherwise, empty when it has none.
        ip_range_end (str | Unset): The last address of the allocatable slice of CIDR. With ip_range_start empty, the
            whole subnet (minus the gateway) is used.
        ip_range_start (str | Unset): The first address of the allocatable slice of CIDR. With ip_range_end empty, the
            whole subnet (minus the gateway) is used.
        kind (NetworkInfoKind | Unset): "overlay" (an isolated virtual network, the default), "vlan" (a VLAN-tagged
            network riding on a shared uplink) or "management" (the built-in network reserved for node management traffic).
        mtu (int | Unset): The MTU vms on this network see, handed out through DHCP (1280-9000, default 1500). An
            overlay network needs an underlay of at least MTU+58 on every node; see Node.underlay_warning.
        name (str | Unset): The network's display name.
        other_cluster_count (int | Unset): Deprecated. Deprecated, read other_clusters instead. 1 when the network is
            available in clusters the caller cannot read too, else 0, never a count of them.
        other_clusters (bool | Unset): True when the network is available in clusters the caller cannot read too, never
            named or counted.
        other_router (bool | Unset): True when the network is attached to a router the caller may not read. Its id and
            name are left out.
        outbound (NetworkOutbound | Unset): How traffic from vms on this network leaves it: path says which way, and the
            rest is set only when path is "router": router is the router the network is attached to, external_network that
            router's external gateway network, external_ip its address there, and snat whether it rewrites the vms'
            addresses to external_ip.
        router_id (str | Unset): The router this network is attached to (a network has at most one). Omitted when
            unrouted, and for a router the caller may not read.
        uplink_id (str | Unset): Set only for a "vlan" network: the uplink it rides in its cluster_id. cluster_uplinks
            has the uplink of every cluster.
        uplink_name (str | Unset): The name of the uplink in uplink_id, for display. Set only for a "vlan" network.
        uuid (str | Unset): The network's id.
        vlan_id (int | Unset): Set only for a "vlan" network; omitted (untagged) otherwise.
        vm_count (int | Unset): The number of VM nics on this network that belong to vms the caller reads.
    """

    bridge_name: str | Unset = UNSET
    built_in: bool | Unset = UNSET
    cidr: str | Unset = UNSET
    cluster_id: str | Unset = UNSET
    cluster_ids: list[str] | Unset = UNSET
    cluster_uplinks: list[ClusterUplink] | Unset = UNSET
    dhcp_enabled: bool | Unset = UNSET
    dhcp_guard: bool | Unset = UNSET
    dns_servers: list[str] | Unset = UNSET
    external: bool | Unset = UNSET
    folder_id: str | Unset = UNSET
    gateway: str | Unset = UNSET
    ip_range_end: str | Unset = UNSET
    ip_range_start: str | Unset = UNSET
    kind: NetworkInfoKind | Unset = UNSET
    mtu: int | Unset = UNSET
    name: str | Unset = UNSET
    other_cluster_count: int | Unset = UNSET
    other_clusters: bool | Unset = UNSET
    other_router: bool | Unset = UNSET
    outbound: NetworkOutbound | Unset = UNSET
    router_id: str | Unset = UNSET
    uplink_id: str | Unset = UNSET
    uplink_name: str | Unset = UNSET
    uuid: str | Unset = UNSET
    vlan_id: int | Unset = UNSET
    vm_count: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        bridge_name = self.bridge_name

        built_in = self.built_in

        cidr = self.cidr

        cluster_id = self.cluster_id

        cluster_ids: list[str] | Unset = UNSET
        if not isinstance(self.cluster_ids, Unset):
            cluster_ids = self.cluster_ids

        cluster_uplinks: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.cluster_uplinks, Unset):
            cluster_uplinks = []
            for cluster_uplinks_item_data in self.cluster_uplinks:
                cluster_uplinks_item = cluster_uplinks_item_data.to_dict()
                cluster_uplinks.append(cluster_uplinks_item)

        dhcp_enabled = self.dhcp_enabled

        dhcp_guard = self.dhcp_guard

        dns_servers: list[str] | Unset = UNSET
        if not isinstance(self.dns_servers, Unset):
            dns_servers = self.dns_servers

        external = self.external

        folder_id = self.folder_id

        gateway = self.gateway

        ip_range_end = self.ip_range_end

        ip_range_start = self.ip_range_start

        kind: str | Unset = UNSET
        if not isinstance(self.kind, Unset):
            kind = self.kind.value

        mtu = self.mtu

        name = self.name

        other_cluster_count = self.other_cluster_count

        other_clusters = self.other_clusters

        other_router = self.other_router

        outbound: dict[str, Any] | Unset = UNSET
        if not isinstance(self.outbound, Unset):
            outbound = self.outbound.to_dict()

        router_id = self.router_id

        uplink_id = self.uplink_id

        uplink_name = self.uplink_name

        uuid = self.uuid

        vlan_id = self.vlan_id

        vm_count = self.vm_count

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if bridge_name is not UNSET:
            field_dict["bridge_name"] = bridge_name
        if built_in is not UNSET:
            field_dict["built_in"] = built_in
        if cidr is not UNSET:
            field_dict["cidr"] = cidr
        if cluster_id is not UNSET:
            field_dict["cluster_id"] = cluster_id
        if cluster_ids is not UNSET:
            field_dict["cluster_ids"] = cluster_ids
        if cluster_uplinks is not UNSET:
            field_dict["cluster_uplinks"] = cluster_uplinks
        if dhcp_enabled is not UNSET:
            field_dict["dhcp_enabled"] = dhcp_enabled
        if dhcp_guard is not UNSET:
            field_dict["dhcp_guard"] = dhcp_guard
        if dns_servers is not UNSET:
            field_dict["dns_servers"] = dns_servers
        if external is not UNSET:
            field_dict["external"] = external
        if folder_id is not UNSET:
            field_dict["folder_id"] = folder_id
        if gateway is not UNSET:
            field_dict["gateway"] = gateway
        if ip_range_end is not UNSET:
            field_dict["ip_range_end"] = ip_range_end
        if ip_range_start is not UNSET:
            field_dict["ip_range_start"] = ip_range_start
        if kind is not UNSET:
            field_dict["kind"] = kind
        if mtu is not UNSET:
            field_dict["mtu"] = mtu
        if name is not UNSET:
            field_dict["name"] = name
        if other_cluster_count is not UNSET:
            field_dict["other_cluster_count"] = other_cluster_count
        if other_clusters is not UNSET:
            field_dict["other_clusters"] = other_clusters
        if other_router is not UNSET:
            field_dict["other_router"] = other_router
        if outbound is not UNSET:
            field_dict["outbound"] = outbound
        if router_id is not UNSET:
            field_dict["router_id"] = router_id
        if uplink_id is not UNSET:
            field_dict["uplink_id"] = uplink_id
        if uplink_name is not UNSET:
            field_dict["uplink_name"] = uplink_name
        if uuid is not UNSET:
            field_dict["uuid"] = uuid
        if vlan_id is not UNSET:
            field_dict["vlan_id"] = vlan_id
        if vm_count is not UNSET:
            field_dict["vm_count"] = vm_count

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.cluster_uplink import ClusterUplink
        from ..models.network_outbound import NetworkOutbound

        d = dict(src_dict)
        bridge_name = d.pop("bridge_name", UNSET)

        built_in = d.pop("built_in", UNSET)

        cidr = d.pop("cidr", UNSET)

        cluster_id = d.pop("cluster_id", UNSET)

        cluster_ids = cast(list[str], d.pop("cluster_ids", UNSET))

        _cluster_uplinks = d.pop("cluster_uplinks", UNSET)
        cluster_uplinks: list[ClusterUplink] | Unset = UNSET
        if _cluster_uplinks is not UNSET:
            cluster_uplinks = []
            for cluster_uplinks_item_data in _cluster_uplinks:
                cluster_uplinks_item = ClusterUplink.from_dict(cluster_uplinks_item_data)

                cluster_uplinks.append(cluster_uplinks_item)

        dhcp_enabled = d.pop("dhcp_enabled", UNSET)

        dhcp_guard = d.pop("dhcp_guard", UNSET)

        dns_servers = cast(list[str], d.pop("dns_servers", UNSET))

        external = d.pop("external", UNSET)

        folder_id = d.pop("folder_id", UNSET)

        gateway = d.pop("gateway", UNSET)

        ip_range_end = d.pop("ip_range_end", UNSET)

        ip_range_start = d.pop("ip_range_start", UNSET)

        _kind = d.pop("kind", UNSET)
        kind: NetworkInfoKind | Unset
        if isinstance(_kind, Unset):
            kind = UNSET
        else:
            kind = NetworkInfoKind(_kind)

        mtu = d.pop("mtu", UNSET)

        name = d.pop("name", UNSET)

        other_cluster_count = d.pop("other_cluster_count", UNSET)

        other_clusters = d.pop("other_clusters", UNSET)

        other_router = d.pop("other_router", UNSET)

        _outbound = d.pop("outbound", UNSET)
        outbound: NetworkOutbound | Unset
        if isinstance(_outbound, Unset):
            outbound = UNSET
        else:
            outbound = NetworkOutbound.from_dict(_outbound)

        router_id = d.pop("router_id", UNSET)

        uplink_id = d.pop("uplink_id", UNSET)

        uplink_name = d.pop("uplink_name", UNSET)

        uuid = d.pop("uuid", UNSET)

        vlan_id = d.pop("vlan_id", UNSET)

        vm_count = d.pop("vm_count", UNSET)

        network_info = cls(
            bridge_name=bridge_name,
            built_in=built_in,
            cidr=cidr,
            cluster_id=cluster_id,
            cluster_ids=cluster_ids,
            cluster_uplinks=cluster_uplinks,
            dhcp_enabled=dhcp_enabled,
            dhcp_guard=dhcp_guard,
            dns_servers=dns_servers,
            external=external,
            folder_id=folder_id,
            gateway=gateway,
            ip_range_end=ip_range_end,
            ip_range_start=ip_range_start,
            kind=kind,
            mtu=mtu,
            name=name,
            other_cluster_count=other_cluster_count,
            other_clusters=other_clusters,
            other_router=other_router,
            outbound=outbound,
            router_id=router_id,
            uplink_id=uplink_id,
            uplink_name=uplink_name,
            uuid=uuid,
            vlan_id=vlan_id,
            vm_count=vm_count,
        )

        network_info.additional_properties = d
        return network_info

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
