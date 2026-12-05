from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.usage_names import UsageNames


T = TypeVar("T", bound="DatastoreClusterUsage")


@_attrs_define
class DatastoreClusterUsage:
    """
    Attributes:
        cluster_id (str | Unset): The cluster.
        system_vms (int | Unset): How many of the platform's own VMs there (a VPN gateway) the caller reads have a disk
            or an ISO on the datastore. They are never named, and those the caller may not read are told by vms.others.
        vms (UsageNames | Unset): The router's load balancers whose address its gateway in the cluster serves from
            outside.
    """

    cluster_id: str | Unset = UNSET
    system_vms: int | Unset = UNSET
    vms: UsageNames | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        cluster_id = self.cluster_id

        system_vms = self.system_vms

        vms: dict[str, Any] | Unset = UNSET
        if not isinstance(self.vms, Unset):
            vms = self.vms.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if cluster_id is not UNSET:
            field_dict["cluster_id"] = cluster_id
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

        system_vms = d.pop("system_vms", UNSET)

        _vms = d.pop("vms", UNSET)
        vms: UsageNames | Unset
        if isinstance(_vms, Unset):
            vms = UNSET
        else:
            vms = UsageNames.from_dict(_vms)

        datastore_cluster_usage = cls(
            cluster_id=cluster_id,
            system_vms=system_vms,
            vms=vms,
        )

        datastore_cluster_usage.additional_properties = d
        return datastore_cluster_usage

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
