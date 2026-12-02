from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.network_outbound_path import NetworkOutboundPath
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.cluster_gateway import ClusterGateway
    from ..models.named_ref import NamedRef


T = TypeVar("T", bound="NetworkOutbound")


@_attrs_define
class NetworkOutbound:
    """How traffic from vms on this network leaves it: path says which way, and the rest is set only when path is "router":
    router is the router the network is attached to, external_network that router's external gateway network,
    external_ip its address there, and snat whether it rewrites the vms' addresses to external_ip.

        Attributes:
            cluster_external_ips (list[ClusterGateway] | Unset): The address the router's gateway holds on external_network
                in each of the network's clusters it routes: vms of each cluster leave through their own cluster's gateway, from
                its address. Set only when path is "router".
            external_ip (str | Unset): Deprecated, read cluster_external_ips instead. The address vms of the cluster
                cluster_id shows leave from; set only when path is "router".
            external_network (NamedRef | Unset): Each name a resource by its id and name: the router the network is attached
                to, and the external network that router's gateway sits on. Each is set only when path is "router", and only for
                a caller who reads it.
            path (NetworkOutboundPath | Unset): "router" when the network is attached to a router that has an external
                gateway: vms send to the router, which routes out through external_network from external_ip. With snat on, the
                router rewrites their addresses to external_ip, so they reach whatever the external network reaches. With snat
                off, they leave with their own addresses, and replies come back only if the upstream network routes the
                network's subnet to external_ip.

                Path is "upstream" for a VLAN network, or the Management network, that is not attached to such a router: vms sit
                directly on a physical network, and whether they get further depends on the routing there, which Uru neither
                configures nor sees.

                Path is "none" for an overlay network that is not attached to a router, or is attached to one without an
                external gateway: vms reach only the network itself and the networks that router connects.
            router (NamedRef | Unset): Each name a resource by its id and name: the router the network is attached to, and
                the external network that router's gateway sits on. Each is set only when path is "router", and only for a
                caller who reads it.
            snat (bool | Unset): Whether the router rewrites the vms' addresses to external_ip; set only when path is
                "router".
    """

    cluster_external_ips: list[ClusterGateway] | Unset = UNSET
    external_ip: str | Unset = UNSET
    external_network: NamedRef | Unset = UNSET
    path: NetworkOutboundPath | Unset = UNSET
    router: NamedRef | Unset = UNSET
    snat: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        cluster_external_ips: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.cluster_external_ips, Unset):
            cluster_external_ips = []
            for cluster_external_ips_item_data in self.cluster_external_ips:
                cluster_external_ips_item = cluster_external_ips_item_data.to_dict()
                cluster_external_ips.append(cluster_external_ips_item)

        external_ip = self.external_ip

        external_network: dict[str, Any] | Unset = UNSET
        if not isinstance(self.external_network, Unset):
            external_network = self.external_network.to_dict()

        path: str | Unset = UNSET
        if not isinstance(self.path, Unset):
            path = self.path.value

        router: dict[str, Any] | Unset = UNSET
        if not isinstance(self.router, Unset):
            router = self.router.to_dict()

        snat = self.snat

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if cluster_external_ips is not UNSET:
            field_dict["cluster_external_ips"] = cluster_external_ips
        if external_ip is not UNSET:
            field_dict["external_ip"] = external_ip
        if external_network is not UNSET:
            field_dict["external_network"] = external_network
        if path is not UNSET:
            field_dict["path"] = path
        if router is not UNSET:
            field_dict["router"] = router
        if snat is not UNSET:
            field_dict["snat"] = snat

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.cluster_gateway import ClusterGateway
        from ..models.named_ref import NamedRef

        d = dict(src_dict)
        _cluster_external_ips = d.pop("cluster_external_ips", UNSET)
        cluster_external_ips: list[ClusterGateway] | Unset = UNSET
        if _cluster_external_ips is not UNSET:
            cluster_external_ips = []
            for cluster_external_ips_item_data in _cluster_external_ips:
                cluster_external_ips_item = ClusterGateway.from_dict(cluster_external_ips_item_data)

                cluster_external_ips.append(cluster_external_ips_item)

        external_ip = d.pop("external_ip", UNSET)

        _external_network = d.pop("external_network", UNSET)
        external_network: NamedRef | Unset
        if isinstance(_external_network, Unset):
            external_network = UNSET
        else:
            external_network = NamedRef.from_dict(_external_network)

        _path = d.pop("path", UNSET)
        path: NetworkOutboundPath | Unset
        if isinstance(_path, Unset):
            path = UNSET
        else:
            path = NetworkOutboundPath(_path)

        _router = d.pop("router", UNSET)
        router: NamedRef | Unset
        if isinstance(_router, Unset):
            router = UNSET
        else:
            router = NamedRef.from_dict(_router)

        snat = d.pop("snat", UNSET)

        network_outbound = cls(
            cluster_external_ips=cluster_external_ips,
            external_ip=external_ip,
            external_network=external_network,
            path=path,
            router=router,
            snat=snat,
        )

        network_outbound.additional_properties = d
        return network_outbound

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
