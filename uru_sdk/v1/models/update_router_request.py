from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="UpdateRouterRequest")


@_attrs_define
class UpdateRouterRequest:
    """
    Attributes:
        cluster_ids (list[str] | Unset): Replaces the clusters the router is available in, one or more. A cluster added
            must be one the router's external network is in (422) with a node to place its gateway on (409), and gets a
            gateway of its own. A cluster taken out must hold no network attached to the router and not be where its VPN
            runs (409, naming them). Every cluster added or taken out needs cluster.attach.
    """

    cluster_ids: list[str] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        cluster_ids: list[str] | Unset = UNSET
        if not isinstance(self.cluster_ids, Unset):
            cluster_ids = self.cluster_ids

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if cluster_ids is not UNSET:
            field_dict["cluster_ids"] = cluster_ids

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        cluster_ids = cast(list[str], d.pop("cluster_ids", UNSET))

        update_router_request = cls(
            cluster_ids=cluster_ids,
        )

        update_router_request.additional_properties = d
        return update_router_request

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
