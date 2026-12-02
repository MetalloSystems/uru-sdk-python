from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="NetworkRouterRule")


@_attrs_define
class NetworkRouterRule:
    """The router the network is attached to and what it allows of the network's set. Omitted when it is attached to none.

    Attributes:
        cluster_ids (list[str] | Unset): The router's clusters the caller reads: the network stays in at least one of
            them.
        join_refused (list[str] | Unset): The clusters the caller reads that the network cannot be put in while attached
            to the router: those the router is not in, and the network is not in already.
        name (str | Unset): The router's name, empty for a caller who may not read the router.
        router_id (str | Unset): The router's id, empty for a caller who may not read the router.
    """

    cluster_ids: list[str] | Unset = UNSET
    join_refused: list[str] | Unset = UNSET
    name: str | Unset = UNSET
    router_id: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        cluster_ids: list[str] | Unset = UNSET
        if not isinstance(self.cluster_ids, Unset):
            cluster_ids = self.cluster_ids

        join_refused: list[str] | Unset = UNSET
        if not isinstance(self.join_refused, Unset):
            join_refused = self.join_refused

        name = self.name

        router_id = self.router_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if cluster_ids is not UNSET:
            field_dict["cluster_ids"] = cluster_ids
        if join_refused is not UNSET:
            field_dict["join_refused"] = join_refused
        if name is not UNSET:
            field_dict["name"] = name
        if router_id is not UNSET:
            field_dict["router_id"] = router_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        cluster_ids = cast(list[str], d.pop("cluster_ids", UNSET))

        join_refused = cast(list[str], d.pop("join_refused", UNSET))

        name = d.pop("name", UNSET)

        router_id = d.pop("router_id", UNSET)

        network_router_rule = cls(
            cluster_ids=cluster_ids,
            join_refused=join_refused,
            name=name,
            router_id=router_id,
        )

        network_router_rule.additional_properties = d
        return network_router_rule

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
