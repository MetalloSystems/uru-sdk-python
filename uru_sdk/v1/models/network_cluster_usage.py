from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.usage_names import UsageNames


T = TypeVar("T", bound="NetworkClusterUsage")


@_attrs_define
class NetworkClusterUsage:
    """
    Attributes:
        cluster_id (str | Unset): The cluster.
        reserved_ips (UsageNames | Unset): The router's load balancers whose address its gateway in the cluster serves
            from outside.
        routers (UsageNames | Unset): The router's load balancers whose address its gateway in the cluster serves from
            outside.
        system_vms (int | Unset): How many of the platform's own VMs there (a VPN gateway) the caller reads have a NIC
            on the network. They are never named, and those the caller may not read are told by vms.others.
        vms (UsageNames | Unset): The router's load balancers whose address its gateway in the cluster serves from
            outside.
    """

    cluster_id: str | Unset = UNSET
    reserved_ips: UsageNames | Unset = UNSET
    routers: UsageNames | Unset = UNSET
    system_vms: int | Unset = UNSET
    vms: UsageNames | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        cluster_id = self.cluster_id

        reserved_ips: dict[str, Any] | Unset = UNSET
        if not isinstance(self.reserved_ips, Unset):
            reserved_ips = self.reserved_ips.to_dict()

        routers: dict[str, Any] | Unset = UNSET
        if not isinstance(self.routers, Unset):
            routers = self.routers.to_dict()

        system_vms = self.system_vms

        vms: dict[str, Any] | Unset = UNSET
        if not isinstance(self.vms, Unset):
            vms = self.vms.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if cluster_id is not UNSET:
            field_dict["cluster_id"] = cluster_id
        if reserved_ips is not UNSET:
            field_dict["reserved_ips"] = reserved_ips
        if routers is not UNSET:
            field_dict["routers"] = routers
        if system_vms is not UNSET:
            field_dict["system_vms"] = system_vms
        if vms is not UNSET:
            field_dict["vms"] = vms

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.usage_names import UsageNames

        d = dict(src_dict)
        cluster_id = d.pop("cluster_id", UNSET)

        _reserved_ips = d.pop("reserved_ips", UNSET)
        reserved_ips: UsageNames | Unset
        if isinstance(_reserved_ips, Unset):
            reserved_ips = UNSET
        else:
            reserved_ips = UsageNames.from_dict(_reserved_ips)

        _routers = d.pop("routers", UNSET)
        routers: UsageNames | Unset
        if isinstance(_routers, Unset):
            routers = UNSET
        else:
            routers = UsageNames.from_dict(_routers)

        system_vms = d.pop("system_vms", UNSET)

        _vms = d.pop("vms", UNSET)
        vms: UsageNames | Unset
        if isinstance(_vms, Unset):
            vms = UNSET
        else:
            vms = UsageNames.from_dict(_vms)

        network_cluster_usage = cls(
            cluster_id=cluster_id,
            reserved_ips=reserved_ips,
            routers=routers,
            system_vms=system_vms,
            vms=vms,
        )

        network_cluster_usage.additional_properties = d
        return network_cluster_usage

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
