from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="CreateRouterRequest")


@_attrs_define
class CreateRouterRequest:
    """
    Attributes:
        name (str): The router's display name.
        cluster_id (str | Unset): Deprecated, name the clusters in cluster_ids instead. With cluster_ids, the router's
            primary cluster, one of them (422 otherwise). Alone, the router's one cluster. Neither means the deployment's
            only cluster, and is refused (422) once the deployment has two or more.
        cluster_ids (list[str] | Unset): The clusters the router is available in, one or more: it routes networks of
            these clusters, with a gateway in each. Each needs cluster.attach.
    """

    name: str
    cluster_id: str | Unset = UNSET
    cluster_ids: list[str] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        cluster_id = self.cluster_id

        cluster_ids: list[str] | Unset = UNSET
        if not isinstance(self.cluster_ids, Unset):
            cluster_ids = self.cluster_ids

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "name": name,
            }
        )
        if cluster_id is not UNSET:
            field_dict["cluster_id"] = cluster_id
        if cluster_ids is not UNSET:
            field_dict["cluster_ids"] = cluster_ids

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        name = d.pop("name")

        cluster_id = d.pop("cluster_id", UNSET)

        cluster_ids = cast(list[str], d.pop("cluster_ids", UNSET))

        create_router_request = cls(
            name=name,
            cluster_id=cluster_id,
            cluster_ids=cluster_ids,
        )

        create_router_request.additional_properties = d
        return create_router_request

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
