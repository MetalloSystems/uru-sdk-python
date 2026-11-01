from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="ClusterUplink")


@_attrs_define
class ClusterUplink:
    """
    Attributes:
        cluster_id (str | Unset): The cluster.
        uplink_id (str | Unset): The uplink the network rides there: one of that cluster's uplinks, or the built-in
            Management uplink.
        uplink_name (str | Unset): The uplink's name, for display. Omitted in a request.
    """

    cluster_id: str | Unset = UNSET
    uplink_id: str | Unset = UNSET
    uplink_name: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        cluster_id = self.cluster_id

        uplink_id = self.uplink_id

        uplink_name = self.uplink_name

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if cluster_id is not UNSET:
            field_dict["cluster_id"] = cluster_id
        if uplink_id is not UNSET:
            field_dict["uplink_id"] = uplink_id
        if uplink_name is not UNSET:
            field_dict["uplink_name"] = uplink_name

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        cluster_id = d.pop("cluster_id", UNSET)

        uplink_id = d.pop("uplink_id", UNSET)

        uplink_name = d.pop("uplink_name", UNSET)

        cluster_uplink = cls(
            cluster_id=cluster_id,
            uplink_id=uplink_id,
            uplink_name=uplink_name,
        )

        cluster_uplink.additional_properties = d
        return cluster_uplink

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
