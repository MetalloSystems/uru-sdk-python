from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.usage_names import UsageNames


T = TypeVar("T", bound="RouterClusterUsage")


@_attrs_define
class RouterClusterUsage:
    """
    Attributes:
        cluster_id (str | Unset): The cluster.
        load_balancers (UsageNames | Unset): The router's load balancers whose address its gateway in the cluster serves
            from outside.
        networks (UsageNames | Unset): The router's load balancers whose address its gateway in the cluster serves from
            outside.
        reserved_ips (UsageNames | Unset): The router's load balancers whose address its gateway in the cluster serves
            from outside.
        vpn (bool | Unset): True when the router's VPN runs in the cluster.
    """

    cluster_id: str | Unset = UNSET
    load_balancers: UsageNames | Unset = UNSET
    networks: UsageNames | Unset = UNSET
    reserved_ips: UsageNames | Unset = UNSET
    vpn: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        cluster_id = self.cluster_id

        load_balancers: dict[str, Any] | Unset = UNSET
        if not isinstance(self.load_balancers, Unset):
            load_balancers = self.load_balancers.to_dict()

        networks: dict[str, Any] | Unset = UNSET
        if not isinstance(self.networks, Unset):
            networks = self.networks.to_dict()

        reserved_ips: dict[str, Any] | Unset = UNSET
        if not isinstance(self.reserved_ips, Unset):
            reserved_ips = self.reserved_ips.to_dict()

        vpn = self.vpn

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if cluster_id is not UNSET:
            field_dict["cluster_id"] = cluster_id
        if load_balancers is not UNSET:
            field_dict["load_balancers"] = load_balancers
        if networks is not UNSET:
            field_dict["networks"] = networks
        if reserved_ips is not UNSET:
            field_dict["reserved_ips"] = reserved_ips
        if vpn is not UNSET:
            field_dict["vpn"] = vpn

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.usage_names import UsageNames

        d = dict(src_dict)
        cluster_id = d.pop("cluster_id", UNSET)

        _load_balancers = d.pop("load_balancers", UNSET)
        load_balancers: UsageNames | Unset
        if isinstance(_load_balancers, Unset):
            load_balancers = UNSET
        else:
            load_balancers = UsageNames.from_dict(_load_balancers)

        _networks = d.pop("networks", UNSET)
        networks: UsageNames | Unset
        if isinstance(_networks, Unset):
            networks = UNSET
        else:
            networks = UsageNames.from_dict(_networks)

        _reserved_ips = d.pop("reserved_ips", UNSET)
        reserved_ips: UsageNames | Unset
        if isinstance(_reserved_ips, Unset):
            reserved_ips = UNSET
        else:
            reserved_ips = UsageNames.from_dict(_reserved_ips)

        vpn = d.pop("vpn", UNSET)

        router_cluster_usage = cls(
            cluster_id=cluster_id,
            load_balancers=load_balancers,
            networks=networks,
            reserved_ips=reserved_ips,
            vpn=vpn,
        )

        router_cluster_usage.additional_properties = d
        return router_cluster_usage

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
