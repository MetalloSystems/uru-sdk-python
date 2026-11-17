from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.create_network_request_kind import CreateNetworkRequestKind
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.cluster_uplink_request import ClusterUplinkRequest


T = TypeVar("T", bound="CreateNetworkRequest")


@_attrs_define
class CreateNetworkRequest:
    """
    Attributes:
        name (str): The network's display name.
        cidr (str | Unset): Required for an overlay network (the default) and optional for a VLAN network, whose ports
            carry a MAC only without one (an external one needs it). An IPv4 subnet of /30 or wider.
        cluster_id (str | Unset): Deprecated, name the clusters in cluster_ids instead. With cluster_ids, the network's
            primary cluster, one of them (422 otherwise). Alone, the network's one cluster. Neither means the deployment's
            only cluster, and is refused (422) once the deployment has two or more.
        cluster_ids (list[str] | Unset): The clusters the network is available in, one or more: vms in any of them can
            be on it. Each needs cluster.attach.
        cluster_uplinks (list[ClusterUplinkRequest] | Unset): For a VLAN network, the uplink it rides in each cluster of
            cluster_ids that uplink_id does not cover: each one of that cluster's uplinks, or the built-in Management
            uplink, which a network rides in every one of its clusters or in none. uplink_id is the uplink of the network's
            primary cluster, and of every cluster when it is Management.
        dhcp_guard (bool | Unset): Drops every DHCP server reply a VM on the network sends, so only the network's own
            DHCP answers its vms. Overlay networks only.
        dns_servers (list[str] | Unset): IPv4 addresses handed out through DHCP.
        enable_dhcp (bool | Unset): Turns on DHCP, so vms get their address, gateway and DNS servers from the network.
            Off by default.
        external (bool | Unset): Marks a VLAN network with a cidr and a gateway as a router gateway and reserved IP
            pool.
        gateway (str | Unset): The IPv4 address of the network's gateway, inside cidr. Required on an external network
            (422 without one), since every router leaving through it takes its default route there, and optional otherwise.
            A router attached to the network uses it on that network. When empty, the first usable address of cidr is the
            router's.
        ip_range_end (str | Unset): The last address vms may be given, inside cidr and not before ip_range_start. Set it
            together with ip_range_start. Empty means the whole subnet.
        ip_range_start (str | Unset): The first address vms may be given, inside cidr. Set it together with
            ip_range_end. Empty means the whole subnet.
        kind (CreateNetworkRequestKind | Unset): Selects "overlay" (default) or "vlan"; "management" is never client-
            requestable. It exists only as the seeded built-in network. Checked by networkKindError rather than a oneof tag,
            so the retired "uplink" gets a 422 that names its replacement.
        mtu (int | Unset): What vms on the network see; omitted or 0 means 1500.
        router_id (str | Unset): Attaches the new network to that router at its gateway; the network is deleted again if
            the attach fails.
        uplink_id (str | Unset): The UUID of the uplink a VLAN network runs on. Required for a VLAN network and not used
            by an overlay one.
        vlan_id (int | Unset): The VLAN tag, 1 to 4094, of a VLAN network. Omitted means untagged.
    """

    name: str
    cidr: str | Unset = UNSET
    cluster_id: str | Unset = UNSET
    cluster_ids: list[str] | Unset = UNSET
    cluster_uplinks: list[ClusterUplinkRequest] | Unset = UNSET
    dhcp_guard: bool | Unset = UNSET
    dns_servers: list[str] | Unset = UNSET
    enable_dhcp: bool | Unset = UNSET
    external: bool | Unset = UNSET
    gateway: str | Unset = UNSET
    ip_range_end: str | Unset = UNSET
    ip_range_start: str | Unset = UNSET
    kind: CreateNetworkRequestKind | Unset = UNSET
    mtu: int | Unset = UNSET
    router_id: str | Unset = UNSET
    uplink_id: str | Unset = UNSET
    vlan_id: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        name = self.name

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

        dhcp_guard = self.dhcp_guard

        dns_servers: list[str] | Unset = UNSET
        if not isinstance(self.dns_servers, Unset):
            dns_servers = self.dns_servers

        enable_dhcp = self.enable_dhcp

        external = self.external

        gateway = self.gateway

        ip_range_end = self.ip_range_end

        ip_range_start = self.ip_range_start

        kind: str | Unset = UNSET
        if not isinstance(self.kind, Unset):
            kind = self.kind.value

        mtu = self.mtu

        router_id = self.router_id

        uplink_id = self.uplink_id

        vlan_id = self.vlan_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "name": name,
            }
        )
        if cidr is not UNSET:
            field_dict["cidr"] = cidr
        if cluster_id is not UNSET:
            field_dict["cluster_id"] = cluster_id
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
        if kind is not UNSET:
            field_dict["kind"] = kind
        if mtu is not UNSET:
            field_dict["mtu"] = mtu
        if router_id is not UNSET:
            field_dict["router_id"] = router_id
        if uplink_id is not UNSET:
            field_dict["uplink_id"] = uplink_id
        if vlan_id is not UNSET:
            field_dict["vlan_id"] = vlan_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.cluster_uplink_request import ClusterUplinkRequest

        d = dict(src_dict)
        name = d.pop("name")

        cidr = d.pop("cidr", UNSET)

        cluster_id = d.pop("cluster_id", UNSET)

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

        _kind = d.pop("kind", UNSET)
        kind: CreateNetworkRequestKind | Unset
        if isinstance(_kind, Unset):
            kind = UNSET
        else:
            kind = CreateNetworkRequestKind(_kind)

        mtu = d.pop("mtu", UNSET)

        router_id = d.pop("router_id", UNSET)

        uplink_id = d.pop("uplink_id", UNSET)

        vlan_id = d.pop("vlan_id", UNSET)

        create_network_request = cls(
            name=name,
            cidr=cidr,
            cluster_id=cluster_id,
            cluster_ids=cluster_ids,
            cluster_uplinks=cluster_uplinks,
            dhcp_guard=dhcp_guard,
            dns_servers=dns_servers,
            enable_dhcp=enable_dhcp,
            external=external,
            gateway=gateway,
            ip_range_end=ip_range_end,
            ip_range_start=ip_range_start,
            kind=kind,
            mtu=mtu,
            router_id=router_id,
            uplink_id=uplink_id,
            vlan_id=vlan_id,
        )

        create_network_request.additional_properties = d
        return create_network_request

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
